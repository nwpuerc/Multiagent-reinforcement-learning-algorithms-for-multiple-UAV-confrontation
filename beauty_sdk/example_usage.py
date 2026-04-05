"""
Beauty SDK 使用示例
演示如何使用美颜功能
"""

import numpy as np
import cv2
from beauty_sdk import BeautyFilter, apply_beauty_effects


def example_basic_usage():
    """基础使用示例"""
    print("=== 基础使用示例 ===")
    
    # 创建美颜滤镜实例
    filter = BeautyFilter()
    
    # 设置各项美颜参数 (0-100)
    filter.set_skin_smooth(60)   # 磨皮强度 60
    filter.set_whiten(40)        # 美白强度 40
    filter.set_blush(30)         # 红润强度 30
    filter.set_face_slim(50)     # 瘦脸强度 50
    filter.set_eye_enlarge(45)   # 大眼强度 45
    
    # 读取图像
    image = cv2.imread('input.jpg')
    if image is None:
        print("未找到输入图像，创建测试图像")
        image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    # 应用美颜效果
    result = filter.process(image)
    
    # 保存结果
    cv2.imwrite('output_basic.jpg', result)
    print("基础示例完成，结果已保存到 output_basic.jpg")


def example_convenience_function():
    """便捷函数使用示例"""
    print("\n=== 便捷函数使用示例 ===")
    
    # 创建测试图像
    image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    # 使用便捷函数一键应用所有效果
    result = apply_beauty_effects(
        image,
        skin_smooth=50,
        whiten=35,
        blush=25,
        face_slim=40,
        eye_enlarge=35
    )
    
    cv2.imwrite('output_convenience.jpg', result)
    print("便捷函数示例完成，结果已保存到 output_convenience.jpg")


def example_with_landmarks():
    """带人脸关键点的示例"""
    print("\n=== 带人脸关键点示例 ===")
    
    # 创建测试图像
    image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    height, width = image.shape[:2]
    
    # 模拟人脸关键点（实际应用中应使用人脸检测库获取）
    # 这里创建一个简单的脸部轮廓
    face_landmarks = np.array([
        [width * 0.4, height * 0.3],   # 左脸颊
        [width * 0.5, height * 0.28],  # 下巴左侧
        [width * 0.5, height * 0.7],   # 下巴底部
        [width * 0.5, height * 0.28],  # 下巴右侧
        [width * 0.6, height * 0.3],   # 右脸颊
    ])
    
    # 眼睛位置
    left_eye = (int(width * 0.35), int(height * 0.4))
    right_eye = (int(width * 0.65), int(height * 0.4))
    
    # 脸颊位置
    left_cheek = (int(width * 0.35), int(height * 0.55))
    right_cheek = (int(width * 0.65), int(height * 0.55))
    
    # 创建滤镜并设置参数
    filter = BeautyFilter()
    filter.set_skin_smooth(70)
    filter.set_whiten(50)
    filter.set_blush(40)
    filter.set_face_slim(60)
    filter.set_eye_enlarge(50)
    
    # 应用美颜效果（带关键点信息）
    result = filter.process(
        image,
        face_landmarks=face_landmarks,
        left_eye_pos=left_eye,
        right_eye_pos=right_eye,
        left_cheek_pos=left_cheek,
        right_cheek_pos=right_cheek
    )
    
    cv2.imwrite('output_landmarks.jpg', result)
    print("带关键点示例完成，结果已保存到 output_landmarks.jpg")


def example_individual_effects():
    """单独应用各个效果示例"""
    print("\n=== 单独效果示例 ===")
    
    # 创建测试图像
    image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    filter = BeautyFilter()
    
    # 只应用磨皮
    filter.set_skin_smooth(80)
    result_smooth = filter.apply_skin_smooth(image)
    cv2.imwrite('output_smooth_only.jpg', result_smooth)
    print("  - 磨皮效果已保存")
    
    # 只应用美白
    filter.set_skin_smooth(0)
    filter.set_whiten(80)
    result_whiten = filter.apply_whiten(image)
    cv2.imwrite('output_whiten_only.jpg', result_whiten)
    print("  - 美白效果已保存")
    
    # 只应用红润
    filter.set_whiten(0)
    filter.set_blush(80)
    result_blush = filter.apply_blush(image)
    cv2.imwrite('output_blush_only.jpg', result_blush)
    print("  - 红润效果已保存")
    
    print("单独效果示例完成")


def example_parameter_ranges():
    """参数范围说明示例"""
    print("\n=== 参数范围说明 ===")
    print("""
    所有美颜参数的取值范围都是 0-100：
    
    - 磨皮 (skin_smooth): 
      0 = 无效果
      30-50 = 轻度磨皮，保留皮肤纹理
      50-70 = 中度磨皮，自然美肤
      70-100 = 重度磨皮，梦幻效果
    
    - 美白 (whiten):
      0 = 无效果
      20-40 = 轻微提亮
      40-60 = 自然美白
      60-100 = 显著美白
    
    - 红润 (blush):
      0 = 无效果
      20-40 = 淡淡红晕
      40-60 = 自然气色
      60-100 = 明显腮红
    
    - 瘦脸 (face_slim):
      0 = 无效果
      20-40 = 微调脸型
      40-60 = 明显瘦脸
      60-100 = 显著小脸
    
    - 大眼 (eye_enlarge):
      0 = 无效果
      20-40 = 自然放大
      40-60 = 明显大眼
      60-100 = 萌系大眼
    """)


if __name__ == "__main__":
    print("Beauty SDK 使用示例\n")
    print("=" * 50)
    
    example_parameter_ranges()
    example_basic_usage()
    example_convenience_function()
    example_with_landmarks()
    example_individual_effects()
    
    print("\n" + "=" * 50)
    print("所有示例执行完成！")
    print("\n提示：在实际使用中，请配合人脸检测库（如 dlib、mediapipe、OpenCV DNN等）")
    print("获取准确的人脸关键点、眼睛位置和脸颊位置，以获得最佳效果。")
