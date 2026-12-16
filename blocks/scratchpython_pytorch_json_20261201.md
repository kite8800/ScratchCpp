下面按当前完整 JSON 重新汇总。当前共 **8 个 PyTorch 类别、168 个积木**，每个积木都已带 `desc` / `desc_i18n.zh`，悬停时会显示中英文说明。

---

## 一、总量汇总

| 类别 | 子分组 | 积木数 |
|---|---|---:|
| PyTorch Import | none | 8 |
| PyTorch Tensor | create 7 / ops 11 / shape 5 / index 4 / math 8 / device 3 | 38 |
| PyTorch Autograd | none | 9 |
| PyTorch NN | none 5 / module 6 / layer 6 / activation 4 / loss 3 / init 2 | 26 |
| PyTorch Data | dataset 4 / dataloader 3 / transform 5 | 12 |
| PyTorch Train | optimizer 3 / loop 8 / eval 5 / save 3 / amp 4 / regularization 2 / earlystop 2 / checkpoint 2 | 29 |
| PyTorch Utils | device 3 / seed 2 / save 2 / misc 3 / logging 4 | 14 |
| PyTorch Demo | linear 2 / mlp 2 / cnn 2 / lstm 2 / autoencoder 2 / gan 2 / transformer 2 / diffusion 6 / transfer 2 / text 2 / timeseries 2 / segmentation 2 / rl 2 / deploy 2 | 32 |
| **合计** |  | **168** |

---

## 二、各类别功能概括

### 1. PyTorch Import：导入

提供 `torch`、`torch.nn`、`torch.nn.functional`、`torch.optim`、`Dataset/DataLoader`、`torchvision` 等导入积木，以及打印版本检查环境。

### 2. PyTorch Tensor：张量

- **create**：创建张量，如 `torch.tensor`、`zeros`、`ones`、`randn`、`arange`、`eye`、`from_numpy`。
- **ops**：逐元素加减乘、矩阵乘、拼接、堆叠、`view/reshape/transpose/squeeze/unsqueeze`。
- **shape**：查看 `shape/size/dtype/device/numel`。
- **index**：索引、切片、布尔掩码、`torch.where`。
- **math**：`sum/mean/max/argmax/relu/sigmoid/softmax/clamp`。
- **device**：`to(device)`、`cpu()`、`cuda()`。

### 3. PyTorch Autograd：自动求导

`requires_grad`、`backward()`、`x.grad`、`detach()`、`no_grad()`、`enable_grad()`、`autograd.grad`、`zero_grad`。核心是“前向记录计算图，反向算梯度”。

### 4. PyTorch NN：神经网络

- **none**：损失创建、前向输出、算 loss、返回全连接、定义 `self.fc`。
- **module**：`class Net(nn.Module)`、实例化、`parameters()`、`train/eval`、`to(device)`。
- **layer**：`Linear/Conv2d/BatchNorm2d/Dropout/LSTM/Embedding`。
- **activation**：`ReLU/Sigmoid/Softmax/Tanh`。
- **loss**：`CrossEntropyLoss/MSELoss/BCEWithLogitsLoss`。
- **init**：Xavier 初始化、偏置置零。

### 5. PyTorch Data：数据

- **dataset**：自定义 `Dataset` 模板、`TensorDataset`、`len`、`dataset[0]`。
- **dataloader**：`DataLoader`、`for x, y in loader`、`next(iter(loader))`。
- **transform**：`ToTensor`、`Normalize`、`Compose`、`MNIST`、`random_split`。

### 6. PyTorch Train：训练

- **optimizer**：`SGD`、`Adam`、`StepLR`。
- **loop**：epoch/batch 循环、搬设备、`zero_grad`、前向、损失、反向、`step`。
- **eval**：`eval()`、`no_grad()`、`argmax`、统计正确数、算准确率。
- **save**：保存/加载 `state_dict`、保存 checkpoint。
- **amp**：混合精度训练：`GradScaler`、`autocast`、缩放反向、`scaler.step/update`。
- **regularization**：梯度裁剪、`AdamW` 权重衰减。
- **earlystop**：早停类、早停触发 `break`。
- **checkpoint**：加载检查点续训、保存 epoch 检查点。

### 7. PyTorch Utils：工具

- **device**：自动选 GPU/CPU、检查 CUDA、清显存缓存。
- **seed**：CPU/GPU 随机种子。
- **save**：字典保存/加载。
- **misc**：`cudnn.benchmark`、打印 CUDA、全局梯度开关。
- **logging**：TensorBoard `SummaryWriter` 导入、创建、记录 scalar、关闭。

### 8. PyTorch Demo：示例

Demo 分“完整可运行示例”和“片段”。完整示例可直接复制运行，片段需要已有上下文变量。

| 子分组 | 内容 | 小白理解 |
|---|---|---|
| `linear` | 线性回归完整示例 + 训练循环片段 | 最简四步：前向→损失→反向→更新 |
| `mlp` | MLP 分类完整示例 + Sequential 模型 | 多层全连接 + ReLU，做分类 |
| `cnn` | CNN 图像分类完整示例 + 卷积块 | `Conv2d→ReLU→MaxPool→展平→Linear` |
| `lstm` | LSTM 序列分类完整示例 + 模型定义 | 输入 `(batch, seq, feature)`，取最后隐藏状态分类 |
| `autoencoder` | 自编码器完整示例 + 编解码结构 | 输入和目标都是 `x`，压缩再还原 |
| `gan` | GAN 完整示例 + 单步训练 | 先训判别器，再训生成器，`G(z).detach()` 不能省 |
| `transformer` | 小 Transformer 完整示例 + 编码器片段 | `Embedding→TransformerEncoder→Linear` |
| `diffusion` | U-Net 定义、噪声调度、单步训练、采样、完整示例、噪声损失 | 先学加噪，再学去噪；U-Net 输入 `xt` 和时间 `t`，预测噪声 |
| `transfer` | ResNet18 迁移学习完整示例 + 冻结主干/换分类头 | 冻结主干，只训练新分类头 |
| `text` | Embedding + LSTM 文本分类完整示例 + 模型定义 | 随机 token 演示，真实任务换词表索引 |
| `timeseries` | LSTM 时间序列回归完整示例 + 模型定义 | 输出连续值，损失用 `MSELoss` |
| `segmentation` | 小型 U-Net 分割完整示例 + BCE 损失 | 逐像素二分类，`mask` 与输出同形状 |
| `rl` | DQN CartPole 完整示例 + 训练 step | 需要 `gym`，演示性质，不保证收敛 |
| `deploy` | TorchScript 导出/加载 + ONNX 导出 | TorchScript 无额外依赖；ONNX 需 `onnx` |

---

## 三、新增内容解释

### Diffusion + U-Net

- `diffusion-unet`：小型 U-Net，含下采样、时间条件注入、上采样、跳连、输出噪声预测。
- `diffusion-schedule`：创建 `betas/alphas/alphas_cumprod/sqrt_*` 调度。
- `diffusion-train-step`：随机 `t` 和噪声，构造 `xt`，U-Net 预测噪声，MSE 损失，反向更新。
- `diffusion-sample`：从纯噪声开始按时间倒序去噪。
- `diffusion-full`：完整 200 步训练示例，打印最终损失。
- `diffusion-loss`：只插入 `F.mse_loss(pred_noise, noise)`。

小白记住公式：`xt = sqrt(alpha_bar) * x0 + sqrt(1 - alpha_bar) * noise`。训练目标是让 U-Net 看着 `xt` 和 `t` 预测 `noise`。

### 迁移学习

`transfer-full` 用 `resnet18(weights=None)` 避免下载；替换 `model.fc`；冻结主干；只训练新头。真实项目把 `weights=None` 换成预训练权重。

### 文本分类

`Embedding→LSTM→Linear`。`torch.randint(0, 100, (8, 20))` 只是随机 token，真实任务要换成词表索引。

### 时间序列

输入形状 `(batch, seq_len, feature)`，`batch_first=True` 对应。输出回归值，损失 `MSELoss`。

### 图像分割

小型 U-Net，`BCEWithLogitsLoss` 做二值分割。多类分割改 `CrossEntropyLoss`，并调整输出通道。

### 强化学习

DQN CartPole，需要 `pip install gym`。代码是教学演示，不保证收敛；真实 RL 需要更多调参。

### 部署

TorchScript 导出/加载；ONNX 导出需要 `pip install onnx`。

### AMP / 正则化 / 早停 / 断点续训 / TensorBoard

- AMP 只在 CUDA 上有意义，CPU 上 `GradScaler` 会退化。
- 梯度裁剪放在 `backward()` 后、`optimizer.step()` 前。
- 早停类 `step(val_loss)` 返回 `True` 时 `break`。
- 断点续训加载后从 `start_epoch` 继续循环。
- TensorBoard 用 `writer.add_scalar("loss", loss.item(), epoch)` 记录。

---

## 四、小白注意

1. **完整示例可直接运行，片段需要上下文**：片段积木依赖 `model / criterion / optimizer / x / y / device` 等变量。
2. **占位符要替换**：`...`、`in_features`、`out_features`、`epochs`、`n_train`、`n_val`、`arr`、`mask`、`cond` 都是占位符。
3. **随机张量不是真实数据**：Demo 里 `torch.randn`、`torch.randint` 只是演示，真实训练换 `DataLoader` 批次。
4. **`optimizer.zero_grad()` 重复出现**：Autograd 和 Train 都有，用一处即可。
5. **`model.train()` / `model.eval()` 要成对使用**：训练前 `train()`，评估前 `eval()`。
6. **评估要包 `with torch.no_grad():`**：省内存，避免记录计算图。
7. **GPU 迁移要同时搬模型和数据**：`model.to(device)`、`x.to(device)`、`y.to(device)`。
8. **`weights=None` 是不下载预训练权重**：迁移学习真实项目改成预训练权重。
9. **GAN 的 `G(z).detach()` 不能省**：否则判别器梯度会回传到生成器。
10. **Diffusion 的 `t` 类型要区分**：索引调度用 `long()`，输入 U-Net 用 `float()`。
11. **RL 需要 `gym`，ONNX 需要 `onnx`，TensorBoard 需要 `tensorboard`**：缺依赖会报错。
12. **AMP 只在 CUDA 上有意义**：CPU 上不要期望加速。
13. **早停和断点续训需要自己维护变量**：`early_stopper`、`start_epoch`、`epoch` 要先定义。
14. **Demo 数字是演示值**：`784`、`10`、`16`、`20`、`100` 等要按真实任务改。
15. **推荐学习顺序**：Import → Tensor → Autograd → NN → Data → Train → Utils → Demo；Demo 先看 `linear`，再看 `mlp/cnn/lstm`，最后看 `diffusion/transfer/rl`。