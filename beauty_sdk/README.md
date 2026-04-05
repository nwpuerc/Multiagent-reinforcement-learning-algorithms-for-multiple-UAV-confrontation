# Beauty SDK - 美颜功能开发包

一个基于 OpenCV 和 NumPy 的 Python 美颜 SDK，提供磨皮、美白、红润、瘦脸、大眼等多种美颜功能。

## 功能特性

- **磨皮**：使用双边滤波算法，在平滑皮肤的同时保留边缘细节
- **美白**：在 HSV 色彩空间调整亮度和对比度，实现自然美白效果
- **红润**：在脸颊区域添加自然红晕，提升气色
- **瘦脸**：基于液化工算法，通过人脸关键点收缩脸部轮廓
- **大眼**：局部放大眼睛区域，实现自然的大眼效果

## 安装依赖

```bash
pip install opencv-python numpy
```

## 快速开始

### 基础用法

```python
from beauty_sdk import BeautyFilter

# 创建美颜滤镜
filter = BeautyFilter()

# 设置美颜参数 (0-100)
filter.set_skin_smooth(60)   # 磨皮
filter.set_whiten(40)        # 美白
filter.set_blush(30)         # 红润
filter.set_face_slim(50)     # 瘦脸
filter.set_eye_enlarge(45)   # 大眼

# 读取并处理图像
import cv2
image = cv2.imread('input.jpg')
result = filter.process(image)

# 保存结果
cv2.imwrite('output.jpg', result)
```

### 便捷函数

```python
from beauty_sdk import apply_beauty_effects
import cv2

image = cv2.imread('input.jpg')

# 一键应用所有效果
result = apply_beauty_effects(
    image,
    skin_smooth=50,
    whiten=35,
    blush=25,
    face_slim=40,
    eye_enlarge=35
)

cv2.imwrite('output.jpg', result)
```

### 带人脸关键点的进阶用法

```python
from beauty_sdk import BeautyFilter
import cv2
import numpy as np

# 假设你已经通过人脸检测库获取了关键点
# 例如使用 mediapipe 或 dlib

filter = BeautyFilter()
filter.set_skin_smooth(70)
filter.set_whiten(50)
filter.set_blush(40)
filter.set_face_slim(60)
filter.set_eye_enlarge(50)

image = cv2.imread('input.jpg')

# 定义关键点位置
face_landmarks = np.array([...])  # 人脸轮廓关键点
left_eye = (x1, y1)               # 左眼中心
right_eye = (x2, y2)              # 右眼中心
left_cheek = (x3, y3)             # 左脸颊
right_cheek = (x4, y4)            # 右脸颊

# 应用美颜
result = filter.process(
    image,
    face_landmarks=face_landmarks,
    left_eye_pos=left_eye,
    right_eye_pos=right_eye,
    left_cheek_pos=left_cheek,
    right_cheek_pos=right_cheek
)

cv2.imwrite('output.jpg', result)
```

## 参数说明

所有美颜参数的取值范围都是 **0-100**：

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| skin_smooth | 磨皮强度 | 30-70 |
| whiten | 美白强度 | 20-60 |
| blush | 红润强度 | 20-50 |
| face_slim | 瘦脸强度 | 20-60 |
| eye_enlarge | 大眼强度 | 20-50 |

### 参数效果等级

**磨皮 (skin_smooth)**:
- 30-50: 轻度磨皮，保留皮肤纹理
- 50-70: 中度磨皮，自然美肤
- 70-100: 重度磨皮，梦幻效果

**美白 (whiten)**:
- 20-40: 轻微提亮
- 40-60: 自然美白
- 60-100: 显著美白

**红润 (blush)**:
- 20-40: 淡淡红晕
- 40-60: 自然气色
- 60-100: 明显腮红

**瘦脸 (face_slim)**:
- 20-40: 微调脸型
- 40-60: 明显瘦脸
- 60-100: 显著小脸

**大眼 (eye_enlarge)**:
- 20-40: 自然放大
- 40-60: 明显大眼
- 60-100: 萌系大眼

## API 参考

### BeautyFilter 类

主要方法：

- `set_skin_smooth(strength)`: 设置磨皮强度
- `set_whiten(strength)`: 设置美白强度
- `set_blush(strength)`: 设置红润强度
- `set_face_slim(strength)`: 设置瘦脸强度
- `set_eye_enlarge(strength)`: 设置大眼强度
- `apply_skin_smooth(image)`: 应用磨皮
- `apply_whiten(image)`: 应用美白
- `apply_blush(image, left_cheek_pos, right_cheek_pos)`: 应用红润
- `apply_face_slim(image, face_landmarks)`: 应用瘦脸
- `apply_eye_enlarge(image, left_eye_pos, right_eye_pos)`: 应用大眼
- `process(image, **kwargs)`: 综合处理，应用所有启用的效果

### 便捷函数

- `create_beauty_filter()`: 创建 BeautyFilter 实例
- `apply_beauty_effects(image, **params)`: 一键应用所有美颜效果

## 运行示例

```bash
cd beauty_sdk
python example_usage.py
```

## 配合人脸检测库使用

为了获得最佳效果，建议配合以下人脸检测库使用：

- **MediaPipe**: Google 开源的多媒体机器学习方案
- **Dlib**: C++ 编写的机器学习工具包
- **OpenCV DNN**: OpenCV 的深度学习模块
- **Face Alignment**: 专门的人脸对齐库

示例（使用 MediaPipe）：

```python
import mediapipe as mp
from beauty_sdk import BeautyFilter

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

image = cv2.imread('input.jpg')
results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

if results.multi_face_landmarks:
    landmarks = results.multi_face_landmarks[0].landmark
    # 提取关键点坐标
    # ...
    
    filter = BeautyFilter()
    # 设置参数并处理
    # ...
```

## 注意事项

1. 输入图像应为 BGR 格式（OpenCV 默认格式）
2. 瘦脸和大眼功能需要准确的人脸关键点才能发挥最佳效果
3. 参数值过高可能导致不自然的效果，建议根据实际需求调整
4. 处理高分辨率图像时可能需要较长时间，可考虑先缩放再处理

## 许可证

MIT License

## 版本历史

- **v1.0.0**: 初始版本，包含磨皮、美白、红润、瘦脸、大眼功能
