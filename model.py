import torch
import torch.nn as nn
import torch.nn.functional as F

# ----------------------------------------------------------------------
# ResNet Utility Functions and Blocks
# ----------------------------------------------------------------------

def conv3x3(in_planes, out_planes, stride=1):
    """3x3 convolution with padding"""
    return nn.Conv2d(in_planes, out_planes, kernel_size=3, stride=stride,
                     padding=1, bias=False)

class BasicBlock(nn.Module):
    """
    Standard ResNet Basic Block (for ResNet18 and ResNet34)
    """
    expansion = 1

    def __init__(self, in_planes, planes, stride=1, dropout_p=0.15):
        super(BasicBlock, self).__init__()
        self.conv1 = conv3x3(in_planes, planes, stride)
        self.bn1 = nn.BatchNorm2d(planes)
        self.relu = nn.ReLU(inplace=True)
        self.dropout = nn.Dropout(p=dropout_p)
        self.conv2 = conv3x3(planes, planes)
        self.bn2 = nn.BatchNorm2d(planes)

        # Shortcut connection
        self.shortcut = nn.Sequential()
        if stride != 1 or in_planes != self.expansion * planes:
            self.shortcut = nn.Sequential(
                nn.Conv2d(in_planes, self.expansion * planes,
                          kernel_size=1, stride=stride, bias=False),
                nn.BatchNorm2d(self.expansion * planes)
            )

    def forward(self, x):
        identity = x

        out = self.conv1(x)
        out = self.bn1(out)
        out = self.relu(out)
        out = self.dropout(out)  # <-- Dropout after first activation

        out = self.conv2(out)
        out = self.bn2(out)

        out += self.shortcut(identity)
        out = self.relu(out)
        out = self.dropout(out)  # <-- Optional: Dropout after residual addition
        return out

# ----------------------------------------------------------------------
# ResNet Model
# ----------------------------------------------------------------------

class ResNet(nn.Module):
    def __init__(self, block, num_blocks, num_classes=100, dropout_p=0.25):
        super(ResNet, self).__init__()
        self.in_planes = 64

        # Initial layer for CIFAR (32x32 input)
        self.conv1 = conv3x3(3, 64, stride=1)
        self.bn1 = nn.BatchNorm2d(64)
        self.relu = nn.ReLU(inplace=True)
        self.dropout_input = nn.Dropout(p=0.1)

        # ResNet layers
        self.layer1 = self._make_layer(block, 64, num_blocks[0], stride=1)
        self.layer2 = self._make_layer(block, 128, num_blocks[1], stride=2)
        self.layer3 = self._make_layer(block, 256, num_blocks[2], stride=2)
        self.layer4 = self._make_layer(block, 512, num_blocks[3], stride=2)

        # Final fully connected layer
        self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
        self.dropout_fc = nn.Dropout(p=dropout_p)
        self.fc = nn.Linear(512 * block.expansion, num_classes)

        # Initialize weights
        for m in self.modules():
            if isinstance(m, nn.Conv2d):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
            elif isinstance(m, nn.BatchNorm2d):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)

    def _make_layer(self, block, planes, num_blocks, stride):
        strides = [stride] + [1] * (num_blocks - 1)
        layers = []
        for stride in strides:
            layers.append(block(self.in_planes, planes, stride))
            self.in_planes = planes * block.expansion
        return nn.Sequential(*layers)

    def forward(self, x):
        # Initial block
        out = self.conv1(x)
        out = self.bn1(out)
        out = self.relu(out)
        out = self.dropout_input(out)

        # Residual blocks
        out = self.layer1(out) # 32x32
        out = self.layer2(out) # 16x16
        out = self.layer3(out) # 8x8
        out = self.layer4(out) # 4x4

        # Classifier
        out = self.avgpool(out)
        out = torch.flatten(out, 1)
        out = self.dropout_fc(out)
        out = self.fc(out)
        return out

def ResNet18(num_classes=100):
    """
    ResNet18 implementation for CIFAR-100 with Dropout regularization
    """
    #return ResNet(BasicBlock, [3, 4, 6, 3], num_classes=num_classes)
    return ResNet(BasicBlock, [2,2,2,2], num_classes=num_classes)

# For training import compatibility
Model1 = ResNet18
