# **CIFAR100_RESNET**

## **CIFAR100 Classification Using RESNET**

## **Overview**
- Deep learning project using PyTorch for CIFAR-100 image classification.
- Implements ResNet18 with dropout regularization for improved generalization.
- Uses Albumentations for advanced data augmentation.

## **Objective**
- Achieve 73% top-1 accuracy on CIFAR100 using any Resnet model.

## **Dataset Overview**
The CIFAR-100 dataset contains 60,000 32×32 colored images across 100 classes (500 images per class):
- Training set: 50,000 images
- Test set: 10,000 images
- A typical CIFAR-100 image is a low-resolution, 32×32 pixel color photograph (using 3 RGB channels).

## **Architecture**

- Custom **ResNet18** adapted for CIFAR-100 (32×32 images).
- BasicBlock with 2 convolutions + BatchNorm + ReLU + Dropout.
- Residual connections maintained for stable gradient flow.
- Final classifier with Adaptive Average Pooling + Dropout + Fully Connected Layer.
- Dropout after residual addition for strong regularization.

### &emsp; **Model Summary**

```
----------------------------------------------------------------
        Layer (type)               Output Shape         Param #
================================================================
            Conv2d-1           [-1, 64, 32, 32]           1,728
       BatchNorm2d-2           [-1, 64, 32, 32]             128
              ReLU-3           [-1, 64, 32, 32]               0
           Dropout-4           [-1, 64, 32, 32]               0
            Conv2d-5           [-1, 64, 32, 32]          36,864
       BatchNorm2d-6           [-1, 64, 32, 32]             128
              ReLU-7           [-1, 64, 32, 32]               0
           Dropout-8           [-1, 64, 32, 32]               0
            Conv2d-9           [-1, 64, 32, 32]          36,864
      BatchNorm2d-10           [-1, 64, 32, 32]             128
             ReLU-11           [-1, 64, 32, 32]               0
          Dropout-12           [-1, 64, 32, 32]               0
       BasicBlock-13           [-1, 64, 32, 32]               0
           Conv2d-14           [-1, 64, 32, 32]          36,864
      BatchNorm2d-15           [-1, 64, 32, 32]             128
             ReLU-16           [-1, 64, 32, 32]               0
          Dropout-17           [-1, 64, 32, 32]               0
           Conv2d-18           [-1, 64, 32, 32]          36,864
      BatchNorm2d-19           [-1, 64, 32, 32]             128
             ReLU-20           [-1, 64, 32, 32]               0
          Dropout-21           [-1, 64, 32, 32]               0
       BasicBlock-22           [-1, 64, 32, 32]               0
           Conv2d-23          [-1, 128, 16, 16]          73,728
      BatchNorm2d-24          [-1, 128, 16, 16]             256
             ReLU-25          [-1, 128, 16, 16]               0
          Dropout-26          [-1, 128, 16, 16]               0
           Conv2d-27          [-1, 128, 16, 16]         147,456
      BatchNorm2d-28          [-1, 128, 16, 16]             256
           Conv2d-29          [-1, 128, 16, 16]           8,192
      BatchNorm2d-30          [-1, 128, 16, 16]             256
             ReLU-31          [-1, 128, 16, 16]               0
          Dropout-32          [-1, 128, 16, 16]               0
       BasicBlock-33          [-1, 128, 16, 16]               0
           Conv2d-34          [-1, 128, 16, 16]         147,456
      BatchNorm2d-35          [-1, 128, 16, 16]             256
             ReLU-36          [-1, 128, 16, 16]               0
          Dropout-37          [-1, 128, 16, 16]               0
           Conv2d-38          [-1, 128, 16, 16]         147,456
      BatchNorm2d-39          [-1, 128, 16, 16]             256
             ReLU-40          [-1, 128, 16, 16]               0
          Dropout-41          [-1, 128, 16, 16]               0
       BasicBlock-42          [-1, 128, 16, 16]               0
           Conv2d-43            [-1, 256, 8, 8]         294,912
      BatchNorm2d-44            [-1, 256, 8, 8]             512
             ReLU-45            [-1, 256, 8, 8]               0
          Dropout-46            [-1, 256, 8, 8]               0
           Conv2d-47            [-1, 256, 8, 8]         589,824
      BatchNorm2d-48            [-1, 256, 8, 8]             512
           Conv2d-49            [-1, 256, 8, 8]          32,768
      BatchNorm2d-50            [-1, 256, 8, 8]             512
             ReLU-51            [-1, 256, 8, 8]               0
          Dropout-52            [-1, 256, 8, 8]               0
       BasicBlock-53            [-1, 256, 8, 8]               0
           Conv2d-54            [-1, 256, 8, 8]         589,824
      BatchNorm2d-55            [-1, 256, 8, 8]             512
             ReLU-56            [-1, 256, 8, 8]               0
          Dropout-57            [-1, 256, 8, 8]               0
           Conv2d-58            [-1, 256, 8, 8]         589,824
      BatchNorm2d-59            [-1, 256, 8, 8]             512
             ReLU-60            [-1, 256, 8, 8]               0
          Dropout-61            [-1, 256, 8, 8]               0
       BasicBlock-62            [-1, 256, 8, 8]               0
           Conv2d-63            [-1, 512, 4, 4]       1,179,648
      BatchNorm2d-64            [-1, 512, 4, 4]           1,024
             ReLU-65            [-1, 512, 4, 4]               0
          Dropout-66            [-1, 512, 4, 4]               0
           Conv2d-67            [-1, 512, 4, 4]       2,359,296
      BatchNorm2d-68            [-1, 512, 4, 4]           1,024
           Conv2d-69            [-1, 512, 4, 4]         131,072
      BatchNorm2d-70            [-1, 512, 4, 4]           1,024
             ReLU-71            [-1, 512, 4, 4]               0
          Dropout-72            [-1, 512, 4, 4]               0
       BasicBlock-73            [-1, 512, 4, 4]               0
           Conv2d-74            [-1, 512, 4, 4]       2,359,296
      BatchNorm2d-75            [-1, 512, 4, 4]           1,024
             ReLU-76            [-1, 512, 4, 4]               0
          Dropout-77            [-1, 512, 4, 4]               0
           Conv2d-78            [-1, 512, 4, 4]       2,359,296
      BatchNorm2d-79            [-1, 512, 4, 4]           1,024
             ReLU-80            [-1, 512, 4, 4]               0
          Dropout-81            [-1, 512, 4, 4]               0
       BasicBlock-82            [-1, 512, 4, 4]               0
AdaptiveAvgPool2d-83            [-1, 512, 1, 1]               0
          Dropout-84                  [-1, 512]               0
           Linear-85                  [-1, 100]          51,300
================================================================
Total params: 11,220,132
Trainable params: 11,220,132
Non-trainable params: 0
----------------------------------------------------------------
```

### &emsp; **Training Setup**
- Optimizer: **AdamW** with weight decay to prevent overfitting.
- Learning rate scheduler: **OneCycleLR** for smooth training and faster convergence.
- Loss function: **CrossEntropyLoss** for multi-class classification.

### &emsp; **Data Augmentation**
- Albumentations transformations:
    - Affine transformations (translation, rotation, scaling)
    - Random cropping & padding
    - Horizontal flipping
    - Coarse dropout (Cutout)
    - Color jitter, RGB shift
    - Gaussian & motion blur, noise injection
- Normalization using CIFAR-100 mean and std.

###  &emsp; **Training Logs**

You can find the training logs [here](logs/final_training_logs.md).

###  &emsp; **Training Graphs**
<table width="100%">
  <tr>
    <td width="50%" align="center">
      <img src="images/accuracy_graphs.png" alt="Accuracy Graph" style="width: 100%; max-width: 400px;"/>
      <br>
      **Figure 1: Training & Testing Accuracies**
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="images/loss_graphs.png" alt="Loss Graph" style="width: 100%; max-width: 400px;"/>
      <br>
      **Figure 3: Training & Testing Losses**
    </td>
  </tr>
</table>

###  &emsp; **Notes**
 - 73% testing accuracy was achieved at epoch 90 without any overfitting. It was achieved by adding droput layers and by adding significant image augmentations.
 - Testing accuracy was almost more than testing accuracy for almost all the epochs but at the end i.e around epoch 85, the training accuracy started to cross the testing accuracy.
 - Further tuning or adding more augmentation techniques could result in a better accuracy without any overfitting.
