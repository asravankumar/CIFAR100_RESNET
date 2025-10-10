```
CUDA Available? True
Using device: cuda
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
...
Estimated Total Size (MB): 62.57
----------------------------------------------------------------

EPOCH: 1
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings...
Epoch=1 Loss=4.3975 Accuracy=3.61: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 4.3975, Accuracy: 1806/50000 (3.61%)



Test set: Average loss: 4.0456, Accuracy: 774/10000 (7.74%)

found best model!!
Saved best model (acc=7.74%) to best_resnet18_cifar100_model.pth

EPOCH: 2
Epoch=2 Loss=4.0757 Accuracy=7.07: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 4.0757, Accuracy: 3534/50000 (7.07%)



Test set: Average loss: 3.8830, Accuracy: 1055/10000 (10.55%)

found best model!!
Saved best model (acc=10.55%) to best_resnet18_cifar100_model.pth

EPOCH: 3
Epoch=3 Loss=3.9042 Accuracy=9.43: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 3.9042, Accuracy: 4716/50000 (9.43%)



Test set: Average loss: 3.7036, Accuracy: 1352/10000 (13.52%)

found best model!!
Saved best model (acc=13.52%) to best_resnet18_cifar100_model.pth

EPOCH: 4
Epoch=4 Loss=3.7388 Accuracy=12.10: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 3.7388, Accuracy: 6052/50000 (12.10%)



Test set: Average loss: 3.3544, Accuracy: 1944/10000 (19.44%)

found best model!!
Saved best model (acc=19.44%) to best_resnet18_cifar100_model.pth

EPOCH: 5
Epoch=5 Loss=3.5839 Accuracy=15.01: 100%|██████████| 391/391 [00:26<00:00, 14.80it/s]

Training set: Average loss: 3.5839, Accuracy: 7506/50000 (15.01%)



Test set: Average loss: 3.3152, Accuracy: 2056/10000 (20.56%)

found best model!!
Saved best model (acc=20.56%) to best_resnet18_cifar100_model.pth

EPOCH: 6
Epoch=6 Loss=3.4510 Accuracy=17.35: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 3.4510, Accuracy: 8674/50000 (17.35%)



Test set: Average loss: 3.0843, Accuracy: 2399/10000 (23.99%)

found best model!!
Saved best model (acc=23.99%) to best_resnet18_cifar100_model.pth

EPOCH: 7
Epoch=7 Loss=3.3177 Accuracy=19.82: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 3.3177, Accuracy: 9910/50000 (19.82%)



Test set: Average loss: 2.8753, Accuracy: 2845/10000 (28.45%)

found best model!!
Saved best model (acc=28.45%) to best_resnet18_cifar100_model.pth

EPOCH: 8
Epoch=8 Loss=3.2013 Accuracy=21.75: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 3.2013, Accuracy: 10875/50000 (21.75%)



Test set: Average loss: 2.7877, Accuracy: 3009/10000 (30.09%)

found best model!!
Saved best model (acc=30.09%) to best_resnet18_cifar100_model.pth

EPOCH: 9
Epoch=9 Loss=3.0926 Accuracy=23.71: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 3.0926, Accuracy: 11856/50000 (23.71%)



Test set: Average loss: 2.7711, Accuracy: 3076/10000 (30.76%)

found best model!!
Saved best model (acc=30.76%) to best_resnet18_cifar100_model.pth

EPOCH: 10
Epoch=10 Loss=2.9849 Accuracy=25.86: 100%|██████████| 391/391 [00:26<00:00, 14.82it/s]

Training set: Average loss: 2.9849, Accuracy: 12930/50000 (25.86%)



Test set: Average loss: 2.6178, Accuracy: 3398/10000 (33.98%)

found best model!!
Saved best model (acc=33.98%) to best_resnet18_cifar100_model.pth

EPOCH: 11
Epoch=11 Loss=2.8916 Accuracy=27.90: 100%|██████████| 391/391 [00:26<00:00, 14.75it/s]

Training set: Average loss: 2.8916, Accuracy: 13951/50000 (27.90%)



Test set: Average loss: 2.4012, Accuracy: 3753/10000 (37.53%)

found best model!!
Saved best model (acc=37.53%) to best_resnet18_cifar100_model.pth

EPOCH: 12
Epoch=12 Loss=2.8018 Accuracy=29.36: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.8018, Accuracy: 14682/50000 (29.36%)



Test set: Average loss: 2.4480, Accuracy: 3781/10000 (37.81%)

found best model!!
Saved best model (acc=37.81%) to best_resnet18_cifar100_model.pth

EPOCH: 13
Epoch=13 Loss=2.7419 Accuracy=30.70: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 2.7419, Accuracy: 15348/50000 (30.70%)



Test set: Average loss: 2.2072, Accuracy: 4191/10000 (41.91%)

found best model!!
Saved best model (acc=41.91%) to best_resnet18_cifar100_model.pth

EPOCH: 14
Epoch=14 Loss=2.6623 Accuracy=32.47: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.6623, Accuracy: 16237/50000 (32.47%)



Test set: Average loss: 2.1132, Accuracy: 4341/10000 (43.41%)

found best model!!
Saved best model (acc=43.41%) to best_resnet18_cifar100_model.pth

EPOCH: 15
Epoch=15 Loss=2.6002 Accuracy=33.74: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 2.6002, Accuracy: 16869/50000 (33.74%)



Test set: Average loss: 2.1279, Accuracy: 4335/10000 (43.35%)


EPOCH: 16
Epoch=16 Loss=2.5372 Accuracy=35.16: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 2.5372, Accuracy: 17581/50000 (35.16%)



Test set: Average loss: 2.1872, Accuracy: 4335/10000 (43.35%)


EPOCH: 17
Epoch=17 Loss=2.5020 Accuracy=35.80: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.5020, Accuracy: 17902/50000 (35.80%)



Test set: Average loss: 2.0678, Accuracy: 4506/10000 (45.06%)

found best model!!
Saved best model (acc=45.06%) to best_resnet18_cifar100_model.pth

EPOCH: 18
Epoch=18 Loss=2.4469 Accuracy=36.93: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.4469, Accuracy: 18463/50000 (36.93%)



Test set: Average loss: 1.9282, Accuracy: 4811/10000 (48.11%)

found best model!!
Saved best model (acc=48.11%) to best_resnet18_cifar100_model.pth

EPOCH: 19
Epoch=19 Loss=2.4033 Accuracy=38.05: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.4033, Accuracy: 19027/50000 (38.05%)



Test set: Average loss: 1.9373, Accuracy: 4771/10000 (47.71%)


EPOCH: 20
Epoch=20 Loss=2.3580 Accuracy=38.76: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 2.3580, Accuracy: 19379/50000 (38.76%)



Test set: Average loss: 2.0030, Accuracy: 4672/10000 (46.72%)


EPOCH: 21
Epoch=21 Loss=2.3190 Accuracy=39.58: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 2.3190, Accuracy: 19789/50000 (39.58%)



Test set: Average loss: 1.8027, Accuracy: 5102/10000 (51.02%)

found best model!!
Saved best model (acc=51.02%) to best_resnet18_cifar100_model.pth

EPOCH: 22
Epoch=22 Loss=2.2809 Accuracy=40.47: 100%|██████████| 391/391 [00:26<00:00, 14.85it/s]

Training set: Average loss: 2.2809, Accuracy: 20235/50000 (40.47%)



Test set: Average loss: 1.8279, Accuracy: 5105/10000 (51.05%)

found best model!!
Saved best model (acc=51.05%) to best_resnet18_cifar100_model.pth

EPOCH: 23
Epoch=23 Loss=2.2502 Accuracy=41.32: 100%|██████████| 391/391 [00:26<00:00, 14.85it/s]

Training set: Average loss: 2.2502, Accuracy: 20662/50000 (41.32%)



Test set: Average loss: 1.7090, Accuracy: 5360/10000 (53.60%)

found best model!!
Saved best model (acc=53.60%) to best_resnet18_cifar100_model.pth

EPOCH: 24
Epoch=24 Loss=2.2196 Accuracy=41.96: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.2196, Accuracy: 20979/50000 (41.96%)



Test set: Average loss: 1.7220, Accuracy: 5297/10000 (52.97%)


EPOCH: 25
Epoch=25 Loss=2.1862 Accuracy=42.82: 100%|██████████| 391/391 [00:26<00:00, 14.85it/s]

Training set: Average loss: 2.1862, Accuracy: 21412/50000 (42.82%)



Test set: Average loss: 1.6496, Accuracy: 5476/10000 (54.76%)

found best model!!
Saved best model (acc=54.76%) to best_resnet18_cifar100_model.pth

EPOCH: 26
Epoch=26 Loss=2.1481 Accuracy=43.64: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 2.1481, Accuracy: 21822/50000 (43.64%)



Test set: Average loss: 1.6615, Accuracy: 5383/10000 (53.83%)


EPOCH: 27
Epoch=27 Loss=2.1267 Accuracy=44.17: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 2.1267, Accuracy: 22085/50000 (44.17%)



Test set: Average loss: 1.6129, Accuracy: 5555/10000 (55.55%)

found best model!!
Saved best model (acc=55.55%) to best_resnet18_cifar100_model.pth

EPOCH: 28
Epoch=28 Loss=2.0996 Accuracy=44.63: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 2.0996, Accuracy: 22316/50000 (44.63%)



Test set: Average loss: 1.5592, Accuracy: 5714/10000 (57.14%)

found best model!!
Saved best model (acc=57.14%) to best_resnet18_cifar100_model.pth

EPOCH: 29
Epoch=29 Loss=2.0726 Accuracy=45.21: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 2.0726, Accuracy: 22606/50000 (45.21%)



Test set: Average loss: 1.4803, Accuracy: 5837/10000 (58.37%)

found best model!!
Saved best model (acc=58.37%) to best_resnet18_cifar100_model.pth

EPOCH: 30
Epoch=30 Loss=2.0426 Accuracy=46.27: 100%|██████████| 391/391 [00:26<00:00, 14.85it/s]

Training set: Average loss: 2.0426, Accuracy: 23135/50000 (46.27%)



Test set: Average loss: 1.5673, Accuracy: 5698/10000 (56.98%)


EPOCH: 31
Epoch=31 Loss=2.0223 Accuracy=46.65: 100%|██████████| 391/391 [00:26<00:00, 14.89it/s]

Training set: Average loss: 2.0223, Accuracy: 23323/50000 (46.65%)



Test set: Average loss: 1.5060, Accuracy: 5815/10000 (58.15%)


EPOCH: 32
Epoch=32 Loss=1.9827 Accuracy=47.33: 100%|██████████| 391/391 [00:26<00:00, 14.90it/s]

Training set: Average loss: 1.9827, Accuracy: 23666/50000 (47.33%)



Test set: Average loss: 1.4310, Accuracy: 5931/10000 (59.31%)

found best model!!
Saved best model (acc=59.31%) to best_resnet18_cifar100_model.pth

EPOCH: 33
Epoch=33 Loss=1.9626 Accuracy=47.77: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 1.9626, Accuracy: 23885/50000 (47.77%)



Test set: Average loss: 1.4903, Accuracy: 5907/10000 (59.07%)


EPOCH: 34
Epoch=34 Loss=1.9385 Accuracy=48.68: 100%|██████████| 391/391 [00:26<00:00, 14.81it/s]

Training set: Average loss: 1.9385, Accuracy: 24340/50000 (48.68%)



Test set: Average loss: 1.4297, Accuracy: 5986/10000 (59.86%)

found best model!!
Saved best model (acc=59.86%) to best_resnet18_cifar100_model.pth

EPOCH: 35
Epoch=35 Loss=1.9137 Accuracy=49.23: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.9137, Accuracy: 24615/50000 (49.23%)



Test set: Average loss: 1.3761, Accuracy: 6111/10000 (61.11%)

found best model!!
Saved best model (acc=61.11%) to best_resnet18_cifar100_model.pth

EPOCH: 36
Epoch=36 Loss=1.8876 Accuracy=49.68: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 1.8876, Accuracy: 24841/50000 (49.68%)



Test set: Average loss: 1.3985, Accuracy: 6092/10000 (60.92%)


EPOCH: 37
Epoch=37 Loss=1.8630 Accuracy=50.35: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.8630, Accuracy: 25174/50000 (50.35%)



Test set: Average loss: 1.3961, Accuracy: 6151/10000 (61.51%)

found best model!!
Saved best model (acc=61.51%) to best_resnet18_cifar100_model.pth

EPOCH: 38
Epoch=38 Loss=1.8512 Accuracy=50.40: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.8512, Accuracy: 25198/50000 (50.40%)



Test set: Average loss: 1.4052, Accuracy: 6139/10000 (61.39%)


EPOCH: 39
Epoch=39 Loss=1.8213 Accuracy=50.93: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.8213, Accuracy: 25463/50000 (50.93%)



Test set: Average loss: 1.3368, Accuracy: 6275/10000 (62.75%)

found best model!!
Saved best model (acc=62.75%) to best_resnet18_cifar100_model.pth

EPOCH: 40
Epoch=40 Loss=1.8056 Accuracy=51.68: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.8056, Accuracy: 25839/50000 (51.68%)



Test set: Average loss: 1.4227, Accuracy: 6095/10000 (60.95%)


EPOCH: 41
Epoch=41 Loss=1.7936 Accuracy=51.84: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 1.7936, Accuracy: 25921/50000 (51.84%)



Test set: Average loss: 1.3046, Accuracy: 6350/10000 (63.50%)

found best model!!
Saved best model (acc=63.50%) to best_resnet18_cifar100_model.pth

EPOCH: 42
Epoch=42 Loss=1.7651 Accuracy=52.67: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 1.7651, Accuracy: 26333/50000 (52.67%)



Test set: Average loss: 1.3121, Accuracy: 6376/10000 (63.76%)

found best model!!
Saved best model (acc=63.76%) to best_resnet18_cifar100_model.pth

EPOCH: 43
Epoch=43 Loss=1.7412 Accuracy=53.23: 100%|██████████| 391/391 [00:26<00:00, 14.82it/s]

Training set: Average loss: 1.7412, Accuracy: 26616/50000 (53.23%)



Test set: Average loss: 1.2958, Accuracy: 6414/10000 (64.14%)

found best model!!
Saved best model (acc=64.14%) to best_resnet18_cifar100_model.pth

EPOCH: 44
Epoch=44 Loss=1.7259 Accuracy=53.59: 100%|██████████| 391/391 [00:26<00:00, 14.82it/s]

Training set: Average loss: 1.7259, Accuracy: 26797/50000 (53.59%)



Test set: Average loss: 1.3093, Accuracy: 6391/10000 (63.91%)


EPOCH: 45
Epoch=45 Loss=1.7012 Accuracy=53.86: 100%|██████████| 391/391 [00:26<00:00, 14.75it/s]

Training set: Average loss: 1.7012, Accuracy: 26929/50000 (53.86%)



Test set: Average loss: 1.3311, Accuracy: 6315/10000 (63.15%)


EPOCH: 46
Epoch=46 Loss=1.6886 Accuracy=54.43: 100%|██████████| 391/391 [00:26<00:00, 14.77it/s]

Training set: Average loss: 1.6886, Accuracy: 27217/50000 (54.43%)



Test set: Average loss: 1.3054, Accuracy: 6426/10000 (64.26%)

found best model!!
Saved best model (acc=64.26%) to best_resnet18_cifar100_model.pth

EPOCH: 47
Epoch=47 Loss=1.6604 Accuracy=55.03: 100%|██████████| 391/391 [00:26<00:00, 14.83it/s]

Training set: Average loss: 1.6604, Accuracy: 27514/50000 (55.03%)



Test set: Average loss: 1.2417, Accuracy: 6564/10000 (65.64%)

found best model!!
Saved best model (acc=65.64%) to best_resnet18_cifar100_model.pth

EPOCH: 48
Epoch=48 Loss=1.6557 Accuracy=54.83: 100%|██████████| 391/391 [00:26<00:00, 14.76it/s]

Training set: Average loss: 1.6557, Accuracy: 27413/50000 (54.83%)



Test set: Average loss: 1.2670, Accuracy: 6528/10000 (65.28%)


EPOCH: 49
Epoch=49 Loss=1.6239 Accuracy=56.08: 100%|██████████| 391/391 [00:26<00:00, 14.69it/s]

Training set: Average loss: 1.6239, Accuracy: 28040/50000 (56.08%)



Test set: Average loss: 1.2623, Accuracy: 6538/10000 (65.38%)


EPOCH: 50
Epoch=50 Loss=1.6081 Accuracy=56.43: 100%|██████████| 391/391 [00:26<00:00, 14.81it/s]

Training set: Average loss: 1.6081, Accuracy: 28216/50000 (56.43%)



Test set: Average loss: 1.2474, Accuracy: 6563/10000 (65.63%)


EPOCH: 51
Epoch=51 Loss=1.5955 Accuracy=56.62: 100%|██████████| 391/391 [00:26<00:00, 14.79it/s]

Training set: Average loss: 1.5955, Accuracy: 28308/50000 (56.62%)



Test set: Average loss: 1.2834, Accuracy: 6539/10000 (65.39%)


EPOCH: 52
Epoch=52 Loss=1.5722 Accuracy=57.24: 100%|██████████| 391/391 [00:26<00:00, 14.73it/s]

Training set: Average loss: 1.5722, Accuracy: 28622/50000 (57.24%)



Test set: Average loss: 1.1870, Accuracy: 6715/10000 (67.15%)

found best model!!
Saved best model (acc=67.15%) to best_resnet18_cifar100_model.pth

EPOCH: 53
Epoch=53 Loss=1.5624 Accuracy=57.35: 100%|██████████| 391/391 [00:26<00:00, 14.80it/s]

Training set: Average loss: 1.5624, Accuracy: 28676/50000 (57.35%)



Test set: Average loss: 1.2622, Accuracy: 6577/10000 (65.77%)


EPOCH: 54
Epoch=54 Loss=1.5467 Accuracy=57.92: 100%|██████████| 391/391 [00:26<00:00, 14.80it/s]

Training set: Average loss: 1.5467, Accuracy: 28962/50000 (57.92%)



Test set: Average loss: 1.2106, Accuracy: 6719/10000 (67.19%)

found best model!!
Saved best model (acc=67.19%) to best_resnet18_cifar100_model.pth

EPOCH: 55
Epoch=55 Loss=1.5208 Accuracy=58.68: 100%|██████████| 391/391 [00:26<00:00, 14.78it/s]

Training set: Average loss: 1.5208, Accuracy: 29339/50000 (58.68%)



Test set: Average loss: 1.2080, Accuracy: 6673/10000 (66.73%)


EPOCH: 56
Epoch=56 Loss=1.4988 Accuracy=58.81: 100%|██████████| 391/391 [00:26<00:00, 14.79it/s]

Training set: Average loss: 1.4988, Accuracy: 29403/50000 (58.81%)



Test set: Average loss: 1.2467, Accuracy: 6684/10000 (66.84%)


EPOCH: 57
Epoch=57 Loss=1.4838 Accuracy=59.40: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 1.4838, Accuracy: 29699/50000 (59.40%)



Test set: Average loss: 1.1916, Accuracy: 6703/10000 (67.03%)


EPOCH: 58
Epoch=58 Loss=1.4648 Accuracy=59.84: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.4648, Accuracy: 29919/50000 (59.84%)



Test set: Average loss: 1.1951, Accuracy: 6744/10000 (67.44%)

found best model!!
Saved best model (acc=67.44%) to best_resnet18_cifar100_model.pth

EPOCH: 59
Epoch=59 Loss=1.4378 Accuracy=60.35: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 1.4378, Accuracy: 30176/50000 (60.35%)



Test set: Average loss: 1.2218, Accuracy: 6730/10000 (67.30%)


EPOCH: 60
Epoch=60 Loss=1.4334 Accuracy=60.76: 100%|██████████| 391/391 [00:26<00:00, 14.86it/s]

Training set: Average loss: 1.4334, Accuracy: 30379/50000 (60.76%)



Test set: Average loss: 1.1966, Accuracy: 6820/10000 (68.20%)

found best model!!
Saved best model (acc=68.20%) to best_resnet18_cifar100_model.pth

EPOCH: 61
Epoch=61 Loss=1.4141 Accuracy=61.11: 100%|██████████| 391/391 [00:26<00:00, 14.89it/s]

Training set: Average loss: 1.4141, Accuracy: 30557/50000 (61.11%)



Test set: Average loss: 1.1460, Accuracy: 6879/10000 (68.79%)

found best model!!
Saved best model (acc=68.79%) to best_resnet18_cifar100_model.pth

EPOCH: 62
Epoch=62 Loss=1.3922 Accuracy=61.63: 100%|██████████| 391/391 [00:26<00:00, 14.91it/s]

Training set: Average loss: 1.3922, Accuracy: 30814/50000 (61.63%)



Test set: Average loss: 1.1580, Accuracy: 6921/10000 (69.21%)

found best model!!
Saved best model (acc=69.21%) to best_resnet18_cifar100_model.pth

EPOCH: 63
Epoch=63 Loss=1.3793 Accuracy=61.93: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.3793, Accuracy: 30964/50000 (61.93%)



Test set: Average loss: 1.1307, Accuracy: 6942/10000 (69.42%)

found best model!!
Saved best model (acc=69.42%) to best_resnet18_cifar100_model.pth

EPOCH: 64
Epoch=64 Loss=1.3530 Accuracy=62.51: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.3530, Accuracy: 31253/50000 (62.51%)



Test set: Average loss: 1.1521, Accuracy: 6934/10000 (69.34%)


EPOCH: 65
Epoch=65 Loss=1.3304 Accuracy=63.10: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.3304, Accuracy: 31550/50000 (63.10%)



Test set: Average loss: 1.1323, Accuracy: 6965/10000 (69.65%)

found best model!!
Saved best model (acc=69.65%) to best_resnet18_cifar100_model.pth

EPOCH: 66
Epoch=66 Loss=1.3221 Accuracy=63.34: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.3221, Accuracy: 31668/50000 (63.34%)



Test set: Average loss: 1.1218, Accuracy: 6958/10000 (69.58%)


EPOCH: 67
Epoch=67 Loss=1.2877 Accuracy=64.23: 100%|██████████| 391/391 [00:26<00:00, 14.85it/s]

Training set: Average loss: 1.2877, Accuracy: 32116/50000 (64.23%)



Test set: Average loss: 1.1105, Accuracy: 6992/10000 (69.92%)

found best model!!
Saved best model (acc=69.92%) to best_resnet18_cifar100_model.pth

EPOCH: 68
Epoch=68 Loss=1.2814 Accuracy=64.24: 100%|██████████| 391/391 [00:26<00:00, 14.84it/s]

Training set: Average loss: 1.2814, Accuracy: 32121/50000 (64.24%)



Test set: Average loss: 1.1486, Accuracy: 6990/10000 (69.90%)


EPOCH: 69
Epoch=69 Loss=1.2593 Accuracy=65.25: 100%|██████████| 391/391 [00:26<00:00, 14.89it/s]

Training set: Average loss: 1.2593, Accuracy: 32625/50000 (65.25%)



Test set: Average loss: 1.1121, Accuracy: 7015/10000 (70.15%)

found best model!!
Saved best model (acc=70.15%) to best_resnet18_cifar100_model.pth

EPOCH: 70
Epoch=70 Loss=1.2306 Accuracy=65.86: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.2306, Accuracy: 32928/50000 (65.86%)



Test set: Average loss: 1.1003, Accuracy: 7096/10000 (70.96%)

found best model!!
Saved best model (acc=70.96%) to best_resnet18_cifar100_model.pth

EPOCH: 71
Epoch=71 Loss=1.2175 Accuracy=66.00: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 1.2175, Accuracy: 33000/50000 (66.00%)



Test set: Average loss: 1.1158, Accuracy: 7053/10000 (70.53%)


EPOCH: 72
Epoch=72 Loss=1.2098 Accuracy=66.25: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 1.2098, Accuracy: 33126/50000 (66.25%)



Test set: Average loss: 1.1222, Accuracy: 7068/10000 (70.68%)


EPOCH: 73
Epoch=73 Loss=1.1857 Accuracy=67.10: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.1857, Accuracy: 33550/50000 (67.10%)



Test set: Average loss: 1.1142, Accuracy: 7111/10000 (71.11%)

found best model!!
Saved best model (acc=71.11%) to best_resnet18_cifar100_model.pth

EPOCH: 74
Epoch=74 Loss=1.1585 Accuracy=67.71: 100%|██████████| 391/391 [00:26<00:00, 14.66it/s]

Training set: Average loss: 1.1585, Accuracy: 33857/50000 (67.71%)



Test set: Average loss: 1.0961, Accuracy: 7102/10000 (71.02%)


EPOCH: 75
Epoch=75 Loss=1.1476 Accuracy=67.86: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 1.1476, Accuracy: 33928/50000 (67.86%)



Test set: Average loss: 1.1047, Accuracy: 7098/10000 (70.98%)


EPOCH: 76
Epoch=76 Loss=1.1388 Accuracy=68.15: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.1388, Accuracy: 34076/50000 (68.15%)



Test set: Average loss: 1.0622, Accuracy: 7217/10000 (72.17%)

found best model!!
Saved best model (acc=72.17%) to best_resnet18_cifar100_model.pth

EPOCH: 77
Epoch=77 Loss=1.1191 Accuracy=68.57: 100%|██████████| 391/391 [00:26<00:00, 14.90it/s]

Training set: Average loss: 1.1191, Accuracy: 34283/50000 (68.57%)



Test set: Average loss: 1.0789, Accuracy: 7186/10000 (71.86%)


EPOCH: 78
Epoch=78 Loss=1.1022 Accuracy=69.23: 100%|██████████| 391/391 [00:26<00:00, 14.63it/s]

Training set: Average loss: 1.1022, Accuracy: 34614/50000 (69.23%)



Test set: Average loss: 1.0903, Accuracy: 7181/10000 (71.81%)


EPOCH: 79
Epoch=79 Loss=1.0795 Accuracy=69.57: 100%|██████████| 391/391 [00:26<00:00, 14.82it/s]

Training set: Average loss: 1.0795, Accuracy: 34786/50000 (69.57%)



Test set: Average loss: 1.0836, Accuracy: 7240/10000 (72.40%)

found best model!!
Saved best model (acc=72.40%) to best_resnet18_cifar100_model.pth

EPOCH: 80
Epoch=80 Loss=1.0721 Accuracy=69.83: 100%|██████████| 391/391 [00:26<00:00, 14.97it/s]

Training set: Average loss: 1.0721, Accuracy: 34915/50000 (69.83%)



Test set: Average loss: 1.0788, Accuracy: 7232/10000 (72.32%)


EPOCH: 81
Epoch=81 Loss=1.0531 Accuracy=70.39: 100%|██████████| 391/391 [00:26<00:00, 14.91it/s]

Training set: Average loss: 1.0531, Accuracy: 35194/50000 (70.39%)



Test set: Average loss: 1.0839, Accuracy: 7217/10000 (72.17%)


EPOCH: 82
Epoch=82 Loss=1.0377 Accuracy=71.07: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 1.0377, Accuracy: 35537/50000 (71.07%)



Test set: Average loss: 1.0753, Accuracy: 7234/10000 (72.34%)


EPOCH: 83
Epoch=83 Loss=1.0174 Accuracy=71.42: 100%|██████████| 391/391 [00:26<00:00, 14.87it/s]

Training set: Average loss: 1.0174, Accuracy: 35708/50000 (71.42%)



Test set: Average loss: 1.0834, Accuracy: 7251/10000 (72.51%)

found best model!!
Saved best model (acc=72.51%) to best_resnet18_cifar100_model.pth

EPOCH: 84
Epoch=84 Loss=1.0129 Accuracy=71.26: 100%|██████████| 391/391 [00:26<00:00, 14.88it/s]

Training set: Average loss: 1.0129, Accuracy: 35630/50000 (71.26%)



Test set: Average loss: 1.0718, Accuracy: 7284/10000 (72.84%)

found best model!!
Saved best model (acc=72.84%) to best_resnet18_cifar100_model.pth

EPOCH: 85
Epoch=85 Loss=0.9916 Accuracy=72.21: 100%|██████████| 391/391 [00:26<00:00, 14.92it/s]

Training set: Average loss: 0.9916, Accuracy: 36106/50000 (72.21%)



Test set: Average loss: 1.0771, Accuracy: 7307/10000 (73.07%)

found best model!!
Saved best model (acc=73.07%) to best_resnet18_cifar100_model.pth

EPOCH: 86
Epoch=86 Loss=0.9944 Accuracy=72.05: 100%|██████████| 391/391 [00:26<00:00, 14.95it/s]

Training set: Average loss: 0.9944, Accuracy: 36026/50000 (72.05%)



Test set: Average loss: 1.0760, Accuracy: 7301/10000 (73.01%)


EPOCH: 87
Epoch=87 Loss=0.9706 Accuracy=72.69: 100%|██████████| 391/391 [00:26<00:00, 14.95it/s]

Training set: Average loss: 0.9706, Accuracy: 36344/50000 (72.69%)



Test set: Average loss: 1.0820, Accuracy: 7294/10000 (72.94%)


EPOCH: 88
Epoch=88 Loss=0.9651 Accuracy=72.64: 100%|██████████| 391/391 [00:26<00:00, 14.97it/s]

Training set: Average loss: 0.9651, Accuracy: 36322/50000 (72.64%)



Test set: Average loss: 1.0799, Accuracy: 7276/10000 (72.76%)


EPOCH: 89
Epoch=89 Loss=0.9596 Accuracy=72.95: 100%|██████████| 391/391 [00:26<00:00, 14.93it/s]

Training set: Average loss: 0.9596, Accuracy: 36477/50000 (72.95%)



Test set: Average loss: 1.0764, Accuracy: 7299/10000 (72.99%)


EPOCH: 90
Epoch=90 Loss=0.9432 Accuracy=73.50: 100%|██████████| 391/391 [00:26<00:00, 14.93it/s]

Training set: Average loss: 0.9432, Accuracy: 36751/50000 (73.50%)



Test set: Average loss: 1.0787, Accuracy: 7303/10000 (73.03%)


EPOCH: 91
Epoch=91 Loss=0.9423 Accuracy=73.71: 100%|██████████| 391/391 [00:26<00:00, 14.96it/s]

Training set: Average loss: 0.9423, Accuracy: 36856/50000 (73.71%)



Test set: Average loss: 1.0829, Accuracy: 7298/10000 (72.98%)


EPOCH: 92
Epoch=92 Loss=0.9421 Accuracy=73.40: 100%|██████████| 391/391 [00:26<00:00, 15.00it/s]

Training set: Average loss: 0.9421, Accuracy: 36701/50000 (73.40%)



Test set: Average loss: 1.0753, Accuracy: 7326/10000 (73.26%)

found best model!!
Saved best model (acc=73.26%) to best_resnet18_cifar100_model.pth

EPOCH: 93
Epoch=93 Loss=0.9360 Accuracy=73.72: 100%|██████████| 391/391 [00:26<00:00, 15.00it/s]

Training set: Average loss: 0.9360, Accuracy: 36860/50000 (73.72%)



Test set: Average loss: 1.0719, Accuracy: 7326/10000 (73.26%)

found best model!!
Saved best model (acc=73.26%) to best_resnet18_cifar100_model.pth

EPOCH: 94
Epoch=94 Loss=0.9247 Accuracy=73.80: 100%|██████████| 391/391 [00:26<00:00, 14.97it/s]

Training set: Average loss: 0.9247, Accuracy: 36901/50000 (73.80%)



Test set: Average loss: 1.0730, Accuracy: 7358/10000 (73.58%)

found best model!!
Saved best model (acc=73.58%) to best_resnet18_cifar100_model.pth

EPOCH: 95
Epoch=95 Loss=0.9286 Accuracy=74.14: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 0.9286, Accuracy: 37070/50000 (74.14%)



Test set: Average loss: 1.0706, Accuracy: 7334/10000 (73.34%)


EPOCH: 96
Epoch=96 Loss=0.9163 Accuracy=74.12: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 0.9163, Accuracy: 37058/50000 (74.12%)



Test set: Average loss: 1.0732, Accuracy: 7323/10000 (73.23%)


EPOCH: 97
Epoch=97 Loss=0.9146 Accuracy=74.16: 100%|██████████| 391/391 [00:26<00:00, 14.98it/s]

Training set: Average loss: 0.9146, Accuracy: 37081/50000 (74.16%)



Test set: Average loss: 1.0749, Accuracy: 7340/10000 (73.40%)


EPOCH: 98
Epoch=98 Loss=0.9220 Accuracy=74.22: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 0.9220, Accuracy: 37108/50000 (74.22%)



Test set: Average loss: 1.0724, Accuracy: 7329/10000 (73.29%)


EPOCH: 99
Epoch=99 Loss=0.9228 Accuracy=73.99: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 0.9228, Accuracy: 36996/50000 (73.99%)



Test set: Average loss: 1.0718, Accuracy: 7324/10000 (73.24%)


EPOCH: 100
Epoch=100 Loss=0.9097 Accuracy=74.21: 100%|██████████| 391/391 [00:26<00:00, 14.99it/s]

Training set: Average loss: 0.9097, Accuracy: 37104/50000 (74.21%)



Test set: Average loss: 1.0706, Accuracy: 7349/10000 (73.49%)

-----------------------------------------
Final Metrics Summary:
Best Test Accuracy: 73.58%
-----------------------------------------
```