import torch
import torch.nn.functional as F
import torch.optim as optim
import torch.nn as nn
from torchvision import datasets, transforms
from tqdm import tqdm
from torchsummary import summary
from torch.optim.lr_scheduler import StepLR, OneCycleLR
import albumentations as A
from albumentations.pytorch import ToTensorV2

# Changed import to use the new model definition
from model import Model1
from utils import plot_metrics

# The train and test functions remain largely the same, but the inner logic for
# test set logging is adjusted slightly for clarity.

def train(model, device, train_loader, optimizer, scheduler, criterion, epoch, train_losses, train_acc):
    model.train()
    pbar = tqdm(train_loader)
    correct = 0
    processed = 0
    total_loss = 0 # Accumulate loss for the whole epoch

    for batch_idx, (data, target) in enumerate(pbar):
        data, target = data.to(device), target.to(device)
        optimizer.zero_grad()

        y_pred = model(data)
        loss = criterion(y_pred, target)
        total_loss += loss.item() * len(data) # Scale loss by batch size

        loss.backward()
        optimizer.step()
        scheduler.step() # Step the scheduler after each batch

        pred = y_pred.argmax(dim=1, keepdim=True)
        correct += pred.eq(target.view_as(pred)).sum().item()
        processed += len(data)
        l = total_loss / processed
        acc = 100. * correct / processed
        pbar.set_description(desc=f'Epoch={epoch} Loss={l:.4f} Accuracy={acc:0.2f}')
    train_loss = total_loss / len(train_loader.dataset)
    train_accuracy = 100. * correct / len(train_loader.dataset)
    train_losses.append(train_loss)
    train_acc.append(train_accuracy)
    print(f'\nTraining set: Average loss: {train_loss:.4f}, Accuracy: {correct}/{len(train_loader.dataset)} ({train_accuracy:.2f}%)\n')

def test(model, device, test_loader, criterion, test_losses, test_acc):
    model.eval()
    test_loss = 0
    correct = 0
    with torch.no_grad():
        for data, target in test_loader:
            data, target = data.to(device), target.to(device)
            output = model(data)

            # Sum up batch loss
            test_loss += criterion(output, target).item() * len(data)

            pred = output.argmax(dim=1, keepdim=True)
            correct += pred.eq(target.view_as(pred)).sum().item()

    test_loss /= len(test_loader.dataset)
    acc = 100. * correct / len(test_loader.dataset)

    test_losses.append(test_loss)
    test_acc.append(acc)

    print(f'\nTest set: Average loss: {test_loss:.4f}, Accuracy: {correct}/{len(test_loader.dataset)} ({acc:.2f}%)\n')
    return acc

def get_data_loaders():
    # CIFAR-100 mean and std (Found from search)
    CIFAR100_MEAN = (0.5071, 0.4865, 0.4409)
    CIFAR100_STD  = (0.2673, 0.2564, 0.2762)

    # Use the normalized mean * 255 for fill value
    fill_value_pixels = tuple(int(m * 255) for m in CIFAR100_MEAN)

    # Corrected Augmentations for Albumentations versions >= 1.0
    train_alb = A.Compose([
        A.Affine(
            translate_percent={"x": 0.0625, "y": 0.0625},  # shift by 2 pixels (0.0625 * 32)
            scale=(0.9, 1.1),                               # scale
            rotate=(-15, 15),                               # rotation
            p=0.5
        ),
        # Fix 1: Changed 'value' to 'pad_value' for A.PadIfNeeded
        A.PadIfNeeded(min_height=40, min_width=40, border_mode=0, fill=fill_value_pixels),
        A.RandomCrop(height=32, width=32), # Crop back to 32x32
        A.HorizontalFlip(p=0.5),
        # Fix 2: Using correct parameters for A.CoarseDropout
        # max_holes, max_height, max_width are standard. fill_value is correct.
        A.CoarseDropout(
            num_holes_range=(1, 1),
            hole_height_range=(16, 16),
            hole_width_range=(16, 16),
            fill=fill_value_pixels,
            fill_mask=None,
            p=0.5
        ),
        # A.CoarseDropout(
        #     max_holes=1,
        #     max_height=8,
        #     max_width=8,
        #     # fill_value is the correct parameter name
        #     fill_value=fill_value_pixels,
        #     p=0.5
        # ),
        A.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1, p=0.7),
        A.RGBShift(r_shift_limit=15, g_shift_limit=15, b_shift_limit=15, p=0.2),
        A.OneOf([
            A.GaussNoise(p=1.0),
            A.ISONoise(color_shift=(0.01, 0.05), intensity=(0.1, 0.5), p=1.0),
        ], p=0.2),
        
        A.OneOf([
            A.MotionBlur(blur_limit=3, p=1.0),
            A.GaussianBlur(blur_limit=3, p=1.0),
        ], p=0.2),
        A.Normalize(mean=CIFAR100_MEAN, std=CIFAR100_STD),
        ToTensorV2(),
    ])

    val_alb = A.Compose([
        A.Normalize(mean=CIFAR100_MEAN, std=CIFAR100_STD),
        ToTensorV2(),
    ])


    # Replaced custom AlbCIFAR10 with a standard function using transforms.Lambda
    # to integrate Albumentations with torchvision.datasets.CIFAR100
    def alb_transform_cifar100(transform):
        def apply_transform(img):
            # img is PIL image, convert to numpy for albumentations
            img_np = np.array(img)
            augmented = transform(image=img_np)
            return augmented["image"]
        return apply_transform

    # Note: Using torchvision's internal ToTensor() for datasets to handle PIL to NumPy conversion
    # if A.ToTensorV2() is used inside the Compose.

    # Fallback to standard torchvision transforms for simple datasets
    class AlbCIFAR100(datasets.CIFAR100):
        def __init__(self, root, train=True, transform=None, download=False):
            super().__init__(root=root, train=train, download=download)
            self.alb_transform = transform

        def __getitem__(self, index):
            img, target = self.data[index], int(self.targets[index])
            # img is HxWxC numpy (uint8)
            if self.alb_transform:
                augmented = self.alb_transform(image=img)
                img = augmented["image"]
            return img, target


    train = AlbCIFAR100(root='./data', train=True, transform=train_alb, download=True)
    test   = AlbCIFAR100(root='./data', train=False, transform=val_alb, download=True)

    SEED = 42 # Changed seed for a fresh start
    cuda = torch.cuda.is_available()
    print("CUDA Available?", cuda)
    torch.manual_seed(SEED)
    if cuda:
        torch.cuda.manual_seed(SEED)

    dataloader_args = dict(shuffle=True, batch_size=128, num_workers=2, pin_memory=True) if cuda \
                      else dict(shuffle=True, batch_size=64)
    train_loader = torch.utils.data.DataLoader(train, **dataloader_args)
    test_loader = torch.utils.data.DataLoader(test, **dataloader_args)
    return train_loader, test_loader, cuda

def perform_training():
    train_loader, test_loader, use_cuda = get_data_loaders()
    device = torch.device("cuda" if use_cuda else "cpu")
    print("Using device:", device)

    number_of_classes = 100 # Changed to 100 for CIFAR-100

    # Using the new model
    model = Model1(number_of_classes).to(device)
    summary(model, input_size=(3, 32, 32)) # CIFAR-100 input size is 32x32

    # Hyperparameters tuned for better performance on CIFAR-100 with ResNet
    criterion = nn.CrossEntropyLoss()
    # Increased max_lr and added weight_decay for deeper model
    # MAX_LR = 0.05
    # WEIGHT_DECAY = 5e-4
    # # SGD is often preferred for ResNet on CIFAR
    # optimizer = optim.SGD(model.parameters(), lr=0.1, momentum=0.9, weight_decay=WEIGHT_DECAY)
    MAX_LR = 0.003 # AdamW typically uses a smaller max_lr (e.g., 1e-3 to 5e-3)
    WEIGHT_DECAY = 0.02 #5e-4
    optimizer = optim.AdamW(model.parameters(), lr=MAX_LR, weight_decay=WEIGHT_DECAY)
    EPOCHS = 100
    scheduler = OneCycleLR(
        optimizer,
        max_lr=MAX_LR, # The new, lower MAX_LR for AdamW
        steps_per_epoch=len(train_loader),
        epochs=EPOCHS,
        pct_start=0.3, # This is a reasonable value
        anneal_strategy="cos",
    )

    SAVE_PATH = "best_resnet_cifar100_model.pth"

    train_losses, test_losses, train_acc, test_acc = [], [], [], []
    best_val_acc = 0.0

    for epoch in range(1, EPOCHS + 1):
        print(f"\nEPOCH: {epoch}")
        train(model, device, train_loader, optimizer, scheduler, criterion, epoch, train_losses, train_acc)
        current_test_acc = test(model, device, test_loader, criterion, test_losses, test_acc)

        # Save model if it's the best performing
        if current_test_acc >= best_val_acc:
            print("found best model!!")
            best_val_acc = current_test_acc
            torch.save({
                "epoch": epoch,
                "model_state": model.state_dict(),
                "optimizer_state": optimizer.state_dict(),
                "val_acc": current_test_acc,
            }, SAVE_PATH)
            print(f"Saved best model (acc={best_val_acc:.2f}%) to {SAVE_PATH}")
            # Target accuracy check: minimum 75%
            # if best_val_acc >= 75.0:
            #     print("Target accuracy of 75.0% reached! Stopping training.")
            #     break

    print("-----------------------------------------")
    print("Final Metrics Summary:")
    print(f"Best Test Accuracy: {best_val_acc:.2f}%")
    print("-----------------------------------------")
    plot_metrics(train_losses, test_losses, train_acc, test_acc)

if __name__ == '__main__':
    # Import numpy for use in get_data_loaders
    import numpy as np
    perform_training()