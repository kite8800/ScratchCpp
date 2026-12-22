
## 汇总说明

本次新增的是 **TensorFlow 类别**，可直接作为新类别对象插入原来的 `DEFAULT_BLOCKS_PYTHON` 数组末尾，或合并进现有配置。类别 id 为 `cat-py-tensorflow`，所有积木 id 都以 `py-tf-` 开头，避免与原有 PyTorch、Python 积木冲突。

### 1. 基础张量积木

包含：

- `import tensorflow as tf`
- `print(tf.__version__)`
- `tf.constant`、`tf.zeros`、`tf.ones`、`tf.random.normal`、`tf.range`、`tf.Variable`
- 加法、乘法、矩阵乘法、拼接、堆叠、reshape、transpose、squeeze、expand_dims
- `x.shape`、`tf.cast`、`tf.reduce_sum`、`tf.reduce_mean`、`tf.argmax`
- `tf.nn.relu`、`tf.nn.softmax`、`tf.where`

这些积木适合做张量创建、形状变换、基础数学和激活函数操作。表达式类积木使用 `mode: 'exp'`，完整语句使用 `mode: 'line'`。

### 2. Keras 模型与训练积木

包含：

- `tf.keras.Sequential`
- `model.add`
- `Dense`、`Conv2D`、`MaxPooling2D`、`Flatten`、`Dropout`、`BatchNormalization`
- `Embedding`、`LSTM`
- `model.compile`
- `model.fit`
- `model.evaluate`
- `model.predict`
- `model.summary`

典型训练流程是：

1. 用 `Sequential` 或函数式 API 建模型。
2. 用 `model.compile` 配置优化器、损失和指标。
3. 用 `model.fit` 训练。
4. 用 `model.evaluate` 评估。
5. 用 `model.predict` 推理。

### 3. 自定义训练与回调

包含：

- `tf.GradientTape`
- `tape.gradient`
- `optimizer.apply_gradients`
- `@tf.function`
- `EarlyStopping`
- `ModelCheckpoint`
- `ReduceLROnPlateau`
- `TensorBoard`

自定义训练适合需要精细控制梯度、损失或训练步骤的场景。普通初学者优先使用 `model.compile + model.fit`，更简单、更不容易出错。

### 4. 数据、保存与部署

包含：

- `tf.data.Dataset.from_tensor_slices`
- `shuffle`、`batch`
- `for x_batch, y_batch in dataset`
- `model.save("model.h5")`
- `tf.keras.models.load_model`
- `tf.saved_model.save`
- `TFLiteConverter`
- `converter.convert()`

保存模型时，`.h5` 适合 Keras 模型快速保存和加载；SavedModel 更适合 TensorFlow 部署；TFLite 适合移动端和嵌入式设备。

### 5. Demo 例子说明

新增了 9 个完整可运行 Demo：

1. **线性回归完整示例**  
   用随机数据拟合 `y = 2x + 1`，演示最基础的 `Dense + compile + fit + evaluate`。

2. **MLP 分类完整示例**  
   输入 784 维特征，输出 10 类，演示全连接分类网络和 `sparse_categorical_crossentropy`。

3. **CNN 图像分类完整示例**  
   输入 `[batch, 28, 28, 1]`，演示 `Conv2D + MaxPooling2D + Flatten + Dense`。

4. **LSTM 文本分类完整示例**  
   输入整数序列 `[batch, timesteps]`，演示 `Embedding + LSTM + Dense`。

5. **自定义训练循环完整示例**  
   演示 `GradientTape + tape.gradient + apply_gradients`，适合学习 TensorFlow 底层训练流程。

6. **迁移学习完整示例**  
   冻结 ResNet50 主干，只训练新的分类头，演示函数式 API 和 `base_model.trainable = False`。

7. **保存与加载完整示例**  
   训练一个小模型，保存为 `model.h5`，再加载并预测。

8. **TFLite 转换完整示例**  
   把 Keras 模型转换为 `model.tflite`，适合移动端部署入门。

9. **TensorBoard 记录完整示例**  
   使用 `TensorBoard` 回调把训练日志写入 `logs` 目录。

10. **tf.data 数据管道完整示例**  
    演示 `from_tensor_slices + shuffle + batch`，并用 `model.fit(dataset)` 直接训练。

## 小白注意

1. **先安装 TensorFlow**  
   运行前需要安装 TensorFlow 2.x，例如：`pip install tensorflow`。如果使用 GPU，需要按官方文档安装对应 CUDA/cuDNN 版本。

2. **确认导入方式**  
   TensorFlow 2.x 中 Keras 通常通过 `tf.keras` 使用。不要混用旧版 `keras` 独立包和 `tf.keras`，否则容易出现版本兼容问题。

3. **数据形状要匹配**  
   - `Dense` 输入通常是二维：`[batch, features]`。
   - `Conv2D` 输入通常是四维：`[batch, height, width, channels]`。
   - `LSTM` 输入通常是三维：`[batch, timesteps, features]`。
   - `Embedding` 输入是整数索引，通常是 `[batch, timesteps]`。

4. **分类损失不要选错**  
   - 标签是整数类别，如 `0, 1, 2`，用 `sparse_categorical_crossentropy`。
   - 标签是 one-hot，如 `[0, 1, 0]`，用 `categorical_crossentropy`。
   - 二分类且输出一个概率值，可用 `binary_crossentropy`。
   - 回归任务用 `mse` 或 `mean_squared_error`。

5. **`model.fit` 前必须先 `compile`**  
   没有 `compile` 就 `fit` 会报错。`compile` 至少要有 `optimizer` 和 `loss`。

6. **自定义训练要成对使用 `GradientTape` 和 `apply_gradients`**  
   先在前向计算时记录梯度，再用 `tape.gradient` 求梯度，最后用 `optimizer.apply_gradients` 更新参数。不要忘记 `zip(grads, model.trainable_variables)`。

7. **迁移学习要冻结主干**  
   常见做法是 `base_model.trainable = False`，只训练新加的分类头。如果数据量较大，也可以解冻部分层做微调，但学习率要小。

8. **保存模型注意格式**  
   `model.save("model.h5")` 适合 Keras 模型；`tf.saved_model.save` 适合 TensorFlow 部署；TFLite 需要再转换。加载时路径要写对，Windows 路径建议使用正斜杠或原始字符串。

9. **TensorBoard 需要单独启动**  
   代码只负责写日志，查看可视化需要运行：`tensorboard --logdir logs`，然后在浏览器打开提示的地址。

10. **随机种子只能提高复现性，不能保证完全一致**  
    GPU 运算、并行顺序、不同 TensorFlow 版本都可能造成细微差异。可用 `tf.keras.utils.set_random_seed(42)` 统一设置。

11. **多行积木插入后要检查缩进**  
   `with`、`for`、`def`、`class` 等积木插入后，光标会落在缩进位置。继续插入子积木时，注意保持 4 空格缩进，不要混用 Tab。

12. **Demo 是教学示例，不是生产代码**  
   Demo 用随机数据快速跑通流程，方便理解 API。真实项目需要替换为真实数据、划分训练集/验证集/测试集、做数据预处理，并保存最佳模型。

13. **报错先看版本和形状**  
   TensorFlow 最常见的问题是版本不匹配、输入形状不对、标签类型不对、损失函数选错。先打印 `tf.__version__`、`x.shape`、`y.dtype`，通常能快速定位。

14. **合并配置时保持 id 唯一**  
   把 `cat-py-tensorflow` 插入数组时，确认没有重复的类别 id 和积木 id。如果原配置已有 TensorFlow 类别，请合并 `none` 数组内容，不要重复定义同一类别。