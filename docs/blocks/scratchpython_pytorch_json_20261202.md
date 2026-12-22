当前完整 JSON 重新汇总。当前共 **8 个 PyTorch 类别、168 个积木**，每个积木都已带 `desc` / `desc_i18n.zh`，悬停时会显示中英文说明。

---

# 一、总量汇总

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

# 二、各类积木详解

## 一、PyTorch Import（8 个）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `import torch` | 导入 PyTorch 主库 | 所有 torch 功能的前提 |
| `import torch.nn as nn` | 导入神经网络模块并简写 `nn` | 后面用 `nn.Linear`、`nn.ReLU` 等 |
| `import torch.nn.functional as F` | 导入函数式接口并简写 `F` | 如 `F.relu(x)`、`F.mse_loss(a,b)` |
| `import torch.optim as optim` | 导入优化器模块并简写 `optim` | 后面用 `optim.Adam`、`optim.SGD` |
| `from torch.utils.data import Dataset, DataLoader` | 导入数据集基类和数据加载器 | 自定义数据集、分批加载要用 |
| `import torchvision` | 导入视觉库 | 图像任务常用 |
| `from torchvision import datasets, transforms, models` | 导入 torchvision 数据集、变换、模型 | 迁移学习、MNIST 常用 |
| `print(torch.__version__)` | 打印 PyTorch 版本 | 检查环境是否装好 |

---

## 二、PyTorch Tensor（38 个）

### create（7）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.tensor([1, 2, 3])` | 用列表创建张量 | 最基础的创建方式 |
| `torch.zeros((2, 3))` | 创建 2×3 全 0 张量 | 形状用元组 |
| `torch.ones((2, 3))` | 创建全 1 张量 | 同上 |
| `torch.randn((2, 3))` | 创建标准正态随机张量 | 演示常用，不是真实数据 |
| `torch.arange(10)` | 创建 0~9 一维张量 | 类似 Python `range` |
| `torch.eye(3)` | 创建 3×3 单位矩阵 | 对角线为 1 |
| `torch.from_numpy(arr)` | NumPy 数组转张量 | 需要先有 `arr` |

### ops（11）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `x + y` | 逐元素相加 | 不是矩阵乘法 |
| `x * y` | 逐元素相乘 | 不是矩阵乘法，矩阵乘用 `@` 或 `matmul` |
| `torch.matmul(x, y)` | 矩阵乘法 | 形状要匹配 |
| `x @ y` | 矩阵乘法简写 | 等价于 `matmul` |
| `torch.cat([x, y], dim=0)` | 沿维度拼接 | 不新增维度 |
| `torch.stack([x, y], dim=0)` | 新增维度堆叠 | 和 `cat` 区别：`stack` 会多一维 |
| `x.view(-1)` | 改变形状，`-1` 自动推算 | 要求内存连续 |
| `x.reshape(-1)` | 改变形状，更灵活 | 不确定时优先 `reshape` |
| `x.transpose(0, 1)` | 交换两个维度 | 矩阵转置常用 |
| `x.squeeze()` | 去掉长度为 1 的维度 | 如 `(1,3,1,1)→(3,)` |
| `x.unsqueeze(0)` | 增加长度为 1 的维度 | 常用于加 batch 维 |

### shape（5）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `x.shape` | 查看形状 | 返回 `torch.Size` |
| `x.size(0)` | 查看第 0 维大小 | 常用来取 batch 大小 |
| `x.dtype` | 查看数据类型 | 如 `float32`、`int64` |
| `x.device` | 查看所在设备 | CPU 或 CUDA |
| `x.numel()` | 元素总数 | 所有维度相乘 |

### index（4）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `x[0]` | 取第一个元素/行 | 最基础索引 |
| `x[:, 0]` | 取所有行第 0 列 | 逗号前是行，后是列 |
| `x[mask]` | 布尔掩码选择 | `mask` 形状要匹配 |
| `torch.where(cond, x, y)` | 条件选择 | 条件真取 `x`，假取 `y` |

### math（8）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `x.sum()` | 求和 | 默认全部元素 |
| `x.mean()` | 求平均 | 默认全部元素 |
| `x.max()` | 求最大值 | 分类时常配合 `argmax` |
| `x.argmax(dim=1)` | 求最大值的索引 | 分类取预测类别常用 |
| `torch.relu(x)` | ReLU 激活 | 负数变 0 |
| `torch.sigmoid(x)` | Sigmoid | 输出 0~1 |
| `torch.softmax(x, dim=1)` | Softmax | 变成概率分布 |
| `torch.clamp(x, 0, 1)` | 截断到 0~1 | 防止数值越界 |

### device（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `x = x.to(device)` | 搬到指定设备 | 训练前模型和数据都要搬 |
| `x.cpu()` | 搬到 CPU | 保存/打印前常用 |
| `x.cuda()` | 搬到 GPU | 需要 CUDA 可用 |

---

## 三、PyTorch Autograd（9 个）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.tensor([1.0, 2.0], requires_grad=True)` | 创建需要梯度的张量 | 浮点张量才能求导 |
| `x.requires_grad_(True)` | 原地开启梯度记录 | 常用于冻结/解冻参数 |
| `loss.backward()` | 反向传播算梯度 | 训练循环核心一步 |
| `x.grad` | 查看梯度 | 反向传播后才有值 |
| `x.detach()` | 从计算图分离 | GAN 里常用，防止梯度回传 |
| `with torch.no_grad():` | 关闭梯度记录 | 评估/推理省内存 |
| `with torch.enable_grad():` | 开启梯度记录 | 嵌套在 `no_grad` 里临时开启 |
| `torch.autograd.grad(loss, x)` | 直接求 loss 对 x 的梯度 | 不用 `backward` 的替代 |
| `optimizer.zero_grad()` | 清空梯度 | 每次反向传播前调用 |

---

## 四、PyTorch NN（26 个）

### none（5）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `criterion = nn.CrossEntropyLoss()` | 创建交叉熵损失 | 多分类常用 |
| `outputs = model(x)` | 前向计算 | 得到模型输出 |
| `loss = criterion(outputs, y)` | 算损失 | `y` 是真实标签 |
| `return self.fc(x)` | 返回全连接输出 | 写在 `forward` 里 |
| `self.fc = nn.Linear(10, 1)` | 定义全连接层 | 输入 10 维，输出 1 维 |

### module（6）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `class Net(nn.Module):` | 定义模型类 | 必须继承 `nn.Module`，实现 `forward` |
| `model = Net()` | 实例化模型 | 定义完类要创建对象 |
| `model.parameters()` | 取所有可训练参数 | 传给优化器 |
| `model.train()` | 训练模式 | 影响 Dropout/BatchNorm |
| `model.eval()` | 评估模式 | 评估前调用 |
| `model = model.to(device)` | 模型搬设备 | 和数据设备一致 |

### layer（6）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `nn.Linear(in_features, out_features)` | 全连接层 | 输入/输出维度要匹配 |
| `nn.Conv2d(1, 32, 3, padding=1)` | 二维卷积 | 输入通道 1，输出 32，卷积核 3 |
| `nn.BatchNorm2d(32)` | 二维批归一化 | 通道数要对上 |
| `nn.Dropout(0.5)` | 随机丢弃 50% | 只在 `train()` 生效 |
| `nn.LSTM(input_size, hidden_size)` | LSTM 层 | 序列任务常用 |
| `nn.Embedding(num_embeddings, embedding_dim)` | 词嵌入 | 输入是整数索引 |

### activation（4）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `nn.ReLU()` | ReLU 层 | 最常用激活 |
| `nn.Sigmoid()` | Sigmoid 层 | 二分类输出常用 |
| `nn.Softmax(dim=1)` | Softmax 层 | 多分类概率 |
| `nn.Tanh()` | Tanh 层 | 输出 -1~1 |

### loss（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `nn.CrossEntropyLoss()` | 多分类交叉熵 | 内部含 Softmax，模型输出不要先 Softmax |
| `nn.MSELoss()` | 均方误差 | 回归任务 |
| `nn.BCEWithLogitsLoss()` | 二分类带 logits 交叉熵 | 输出层不要先 Sigmoid |

### init（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `nn.init.xavier_uniform_(self.fc.weight)` | Xavier 初始化权重 | 带下划线是原地操作 |
| `nn.init.zeros_(self.fc.bias)` | 偏置置零 | 常和权重初始化一起用 |

---

## 五、PyTorch Data（12 个）

### dataset（4）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `class MyDataset(Dataset):` | 自定义数据集模板 | 必须实现 `__len__` 和 `__getitem__` |
| `dataset = TensorDataset(x, y)` | 打包特征和标签 | 最简单数据集 |
| `len(dataset)` | 样本数 | DataLoader 也会用 |
| `dataset[0]` | 取一条样本 | 返回 `(x, y)` |

### dataloader（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `loader = DataLoader(dataset, batch_size=32, shuffle=True)` | 创建分批加载器 | 每批 32，打乱 |
| `for x, y in loader:` | 遍历批次 | 训练循环常用 |
| `next(iter(loader))` | 手动取一批 | 调试用 |

### transform（5）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `transform = transforms.ToTensor()` | 图像转张量 | 常放 `Compose` 里 |
| `transform = transforms.Normalize((0.5,), (0.5,))` | 标准化 | 均值和标准差要匹配数据 |
| `transform = transforms.Compose([...])` | 组合变换 | 按顺序执行 |
| `dataset = datasets.MNIST(...)` | 加载 MNIST | 需要网络下载或本地数据 |
| `train_set, val_set = random_split(...)` | 随机切分 | `[n_train, n_val]` 是数量 |

---

## 六、PyTorch Train（29 个）

### optimizer（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `optim.SGD(model.parameters(), lr=0.01)` | SGD 优化器 | 学习率 `lr` 要调 |
| `optim.Adam(model.parameters(), lr=1e-3)` | Adam 优化器 | 常用默认选择 |
| `optim.lr_scheduler.StepLR(...)` | 阶梯学习率 | 每 `step_size` 轮乘 `gamma` |

### loop（8）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `for epoch in range(epochs):` | 训练多轮 | `epochs` 要先定义 |
| `for x, y in loader:` | 遍历批次 | 每轮所有批次 |
| `x, y = x.to(device), y.to(device)` | 数据搬设备 | 和模型设备一致 |
| `optimizer.zero_grad()` | 清梯度 | 反向传播前必须 |
| `outputs = model(x)` | 前向 | 得到预测 |
| `loss = criterion(outputs, y)` | 算损失 | 用真实标签 |
| `loss.backward()` | 反向传播 | 算梯度 |
| `optimizer.step()` | 更新参数 | 用梯度更新 |

### eval（5）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `model.eval()` | 评估模式 | 评估前调用 |
| `with torch.no_grad():` | 关闭梯度 | 评估省内存 |
| `preds = outputs.argmax(dim=1)` | 取预测类别 | 分类常用 |
| `correct = (preds == y).sum().item()` | 统计正确数 | `.item()` 转 Python 数 |
| `accuracy = correct / len(dataset)` | 算准确率 | 验证集要换 `len(val_dataset)` |

### save（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.save(model.state_dict(), "model.pth")` | 保存模型参数 | 推荐保存 `state_dict` |
| `model.load_state_dict(torch.load(...))` | 加载参数 | 先建同结构模型 |
| `torch.save({...}, "ckpt.pth")` | 保存模型+优化器 | 续训用 |

### amp（4）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `scaler = torch.cuda.amp.GradScaler()` | 创建梯度缩放器 | 混合精度训练用 |
| `with torch.cuda.amp.autocast():` | 混合精度前向 | 只在 CUDA 有意义 |
| `scaler.scale(loss).backward()` | 缩放后反向 | 替代普通 `backward` |
| `scaler.step(optimizer); scaler.update()` | 更新并调整缩放 | 替代普通 `step` |

### regularization（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)` | 梯度裁剪 | 放 `backward` 后、`step` 前 |
| `optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)` | AdamW | 带权重衰减，防过拟合 |

### earlystop（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `class EarlyStopping:` | 早停类 | `step(val_loss)` 返回是否该停 |
| `if early_stopper.step(val_loss): break` | 触发早停 | 跳出 epoch 循环 |

### checkpoint（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| 加载检查点 | 恢复模型/优化器/epoch | `start_epoch = ckpt["epoch"] + 1` |
| 保存 epoch 检查点 | 保存 epoch+模型+优化器 | 续训用 |

---

## 七、PyTorch Utils（14 个）

### device（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `device = torch.device(...)` | 自动选 GPU/CPU | 训练脚本开头常用 |
| `torch.cuda.is_available()` | 检查 CUDA | 返回布尔 |
| `torch.cuda.empty_cache()` | 清显存缓存 | 显存不足时试 |

### seed（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.manual_seed(42)` | CPU 随机种子 | 结果可复现 |
| `torch.cuda.manual_seed_all(42)` | 所有 GPU 种子 | 多卡时用 |

### save（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.save({"model": ...}, "model.pth")` | 字典保存 | 加载后取键 |
| `torch.load("model.pth", map_location=device)` | 加载到指定设备 | 避免 GPU 文件在 CPU 报错 |

### misc（3）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `torch.backends.cudnn.benchmark = True` | cuDNN 自动选算法 | 可能加速，输入形状固定时更稳 |
| `print(torch.cuda.is_available())` | 打印 CUDA 可用性 | 调试环境 |
| `torch.set_grad_enabled(True)` | 全局梯度开关 | 少用，优先 `no_grad` |

### logging（4）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `from torch.utils.tensorboard import SummaryWriter` | 导入 TensorBoard | 需要装 `tensorboard` |
| `writer = SummaryWriter("runs/exp1")` | 创建写入器 | 日志目录 |
| `writer.add_scalar("loss", loss.item(), epoch)` | 记录标量 | 看 loss 曲线 |
| `writer.close()` | 关闭写入器 | 训练结束调用 |

---

## 八、PyTorch Demo（32 个）

### linear（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `linear-full` | 完整线性回归 | 生成 `y=2x+1`，`Linear(1,1)`+`MSELoss`+`SGD` 训练 100 轮 |
| `linear-train` | 训练循环片段 | 需要已有 `model/criterion/optimizer/x/y` |

### mlp（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `mlp-full` | 完整 MLP 分类 | `784→128→10`，`CrossEntropyLoss`+`Adam` |
| `mlp-seq` | Sequential 简洁模型 | 适合快速搭网络 |

### cnn（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `cnn-full` | 完整 CNN 分类 | `Conv2d→ReLU→MaxPool→view→Linear`，输入 `(16,1,28,28)` |
| `cnn-block` | 卷积块 | 只定义 `features` |

### lstm（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `lstm-full` | 完整 LSTM 序列分类 | 输入 `(batch, seq, feature)`，取 `h_n[-1]` |
| `lstm-model` | LSTM 模型类 | 只定义模型 |

### autoencoder（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `ae-full` | 完整自编码器 | 输入和目标都是 `x`，压缩再还原 |
| `ae-block` | 编解码结构 | 只定义 `encoder/decoder` |

### gan（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `gan-full` | 完整 GAN | 先训 D 再训 G，`G(z).detach()` 不能省 |
| `gan-step` | 单步 GAN 训练 | D 一步、G 一步 |

### transformer（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `transformer-full` | 小 Transformer | `Embedding→TransformerEncoder→Linear` |
| `transformer-enc` | 编码器片段 | 只构建 `layer/encoder` |

### diffusion（6）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `diffusion-unet` | 小型 U-Net | 下采样+时间条件+上采样+跳连，预测噪声 |
| `diffusion-schedule` | 噪声调度 | `betas/alphas/alphas_cumprod/sqrt_*` |
| `diffusion-train-step` | 单步训练 | 随机 `t` 和噪声，构造 `xt`，MSE 损失 |
| `diffusion-sample` | 反向采样 | 从纯噪声逐步去噪 |
| `diffusion-full` | 完整训练示例 | 200 步训练，打印损失 |
| `diffusion-loss` | 噪声损失 | `F.mse_loss(pred_noise, noise)` |

小白记住：`xt = sqrt(alpha_bar)*x0 + sqrt(1-alpha_bar)*noise`，U-Net 学“预测 noise”。

### transfer（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `transfer-full` | ResNet18 迁移学习 | 替换 `model.fc`，冻结主干，只训新头；`weights=None` 避免下载 |
| `transfer-freeze` | 冻结/换头片段 | 需要已有 `model` 和 `num_classes` |

### text（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `text-full` | 文本分类完整示例 | `Embedding→LSTM→Linear`，随机 token 演示 |
| `text-model` | LSTM 文本模型 | 只定义模型 |

### timeseries（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `timeseries-full` | 时间序列回归 | 输入 `(16,20,1)`，输出 1 个连续值 |
| `timeseries-model` | LSTM 回归模型 | `batch_first=True` 对应 `(batch,seq,feature)` |

### segmentation（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `seg-full` | 小型 U-Net 分割 | 二值分割，`BCEWithLogitsLoss` |
| `seg-loss` | 分割损失 | 输出 logits 和 `mask` 同形状 |

### rl（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `rl-full` | DQN CartPole | 需要 `gym`，教学演示，不保证收敛 |
| `rl-step` | DQN 训练 step | 用目标网络算 target |

### deploy（2）

| 积木 | 作用 | 小白理解/注意 |
|---|---|---|
| `deploy-torchscript` | TorchScript 导出/加载 | 无额外依赖 |
| `deploy-onnx` | 导出 ONNX | 需要 `onnx` |

---

## 三、PyTorch Demo：示例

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

## 四、新增内容解释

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

## 五、小白注意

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
