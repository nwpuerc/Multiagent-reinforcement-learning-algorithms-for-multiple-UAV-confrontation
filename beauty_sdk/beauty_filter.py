"""
Beauty SDK - 美颜功能模块
包含：磨皮、美白、红润、基础瘦脸、大眼功能
"""

import numpy as np
import cv2
from typing import Tuple, Optional


class BeautyFilter:
    """美颜滤镜类，提供多种美颜功能"""
    
    def __init__(self):
        self.skin_smooth_strength = 0.0  # 磨皮强度 0-100
        self.whiten_strength = 0.0       # 美白强度 0-100
        self.blush_strength = 0.0        # 红润强度 0-100
        self.face_slim_strength = 0.0    # 瘦脸强度 0-100
        self.eye_enlarge_strength = 0.0  # 大眼强度 0-100
        
    def set_skin_smooth(self, strength: float) -> None:
        """设置磨皮强度"""
        self.skin_smooth_strength = np.clip(strength, 0, 100)
        
    def set_whiten(self, strength: float) -> None:
        """设置美白强度"""
        self.whiten_strength = np.clip(strength, 0, 100)
        
    def set_blush(self, strength: float) -> None:
        """设置红润强度"""
        self.blush_strength = np.clip(strength, 0, 100)
        
    def set_face_slim(self, strength: float) -> None:
        """设置瘦脸强度"""
        self.face_slim_strength = np.clip(strength, 0, 100)
        
    def set_eye_enlarge(self, strength: float) -> None:
        """设置大眼强度"""
        self.eye_enlarge_strength = np.clip(strength, 0, 100)
    
    def reset(self) -> None:
        """重置所有参数为默认值"""
        self.skin_smooth_strength = 0.0
        self.whiten_strength = 0.0
        self.blush_strength = 0.0
        self.face_slim_strength = 0.0
        self.eye_enlarge_strength = 0.0
    
    def apply_skin_smooth(self, image: np.ndarray) -> np.ndarray:
        """
        磨皮功能 - 使用双边滤波实现
        保留边缘的同时平滑皮肤纹理
        """
        if self.skin_smooth_strength <= 0:
            return image
            
        # 强度映射到双边滤波参数
        d = int(5 + (self.skin_smooth_strength / 100) * 10)  # 邻域直径 5-15
        sigma_color = 15 + (self.skin_smooth_strength / 100) * 60  # 颜色方差 15-75
        sigma_space = 15 + (self.skin_smooth_strength / 100) * 60  # 空间方差 15-75
        
        # 确保直径为奇数
        if d % 2 == 0:
            d += 1
            
        smoothed = cv2.bilateralFilter(image, d, sigma_color, sigma_space)
        
        # 与原图混合
        alpha = self.skin_smooth_strength / 100
        result = cv2.addWeighted(image, 1 - alpha, smoothed, alpha, 0)
        
        return result
    
    def apply_whiten(self, image: np.ndarray) -> np.ndarray:
        """
        美白功能 - 调整亮度和对比度
        主要在HSV色彩空间调整明度通道
        """
        if self.whiten_strength <= 0:
            return image
            
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
        
        # 调整V通道（明度）
        v_channel = hsv[:, :, 2]
        
        # 计算调整量
        brightness_increase = (self.whiten_strength / 100) * 30
        contrast_factor = 1 + (self.whiten_strength / 100) * 0.2
        
        # 应用调整
        v_channel = v_channel * contrast_factor + brightness_increase
        v_channel = np.clip(v_channel, 0, 255)
        
        hsv[:, :, 2] = v_channel
        result = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        
        # 与原图混合
        alpha = self.whiten_strength / 100
        final_result = cv2.addWeighted(image, 1 - alpha * 0.7, result, alpha * 0.7, 0)
        
        return final_result
    
    def apply_blush(self, image: np.ndarray, 
                    left_cheek_pos: Optional[Tuple[int, int]] = None,
                    right_cheek_pos: Optional[Tuple[int, int]] = None) -> np.ndarray:
        """
        红润功能 - 在脸颊区域添加红晕效果
        需要提供左右脸颊的位置坐标
        """
        if self.blush_strength <= 0:
            return image
            
        result = image.copy()
        height, width = result.shape[:2]
        
        # 如果未提供位置，使用默认位置（图像中部偏下）
        if left_cheek_pos is None:
            left_cheek_pos = (int(width * 0.35), int(height * 0.55))
        if right_cheek_pos is None:
            right_cheek_pos = (int(width * 0.65), int(height * 0.55))
        
        # 创建红润蒙版
        mask = np.zeros(result.shape[:2], dtype=np.float32)
        radius = int(min(width, height) * 0.08)
        
        # 在脸颊位置绘制圆形渐变
        for pos in [left_cheek_pos, right_cheek_pos]:
            center = pos
            y, x = np.ogrid[:height, :width]
            dist = np.sqrt((x - center[0])**2 + (y - center[1])**2)
            gradient = np.maximum(0, 1 - dist / radius)
            gradient = gradient ** 2  # 使渐变更柔和
            mask = np.maximum(mask, gradient)
        
        # 应用红润效果（增加红色和蓝色通道）
        blush_intensity = self.blush_strength / 100
        result_float = result.astype(np.float32)
        
        # BGR格式：增加B和R通道
        result_float[:, :, 0] = np.clip(result_float[:, :, 0] + mask * 40 * blush_intensity, 0, 255)
        result_float[:, :, 2] = np.clip(result_float[:, :, 2] + mask * 30 * blush_intensity, 0, 255)
        
        # 与原图混合
        alpha = blush_intensity
        final_result = cv2.addWeighted(result, 1 - alpha, result_float.astype(np.uint8), alpha, 0)
        
        return final_result
    
    def apply_face_slim(self, image: np.ndarray,
                        face_landmarks: Optional[np.ndarray] = None) -> np.ndarray:
        """
        基础瘦脸功能 - 使用液化工算法收缩脸部轮廓
        需要人脸关键点信息
        """
        if self.face_slim_strength <= 0:
            return image
            
        result = image.copy()
        height, width = result.shape[:2]
        
        # 如果没有提供关键点，返回原图
        if face_landmarks is None:
            return result
        
        # 创建位移映射
        map_x = np.arange(width, dtype=np.float32)
        map_y = np.arange(height, dtype=np.float32)
        map_x, map_y = np.meshgrid(map_x, map_y)
        
        # 瘦脸强度因子
        slim_factor = self.face_slim_strength / 100
        
        # 对脸部轮廓关键点应用向内收缩
        # 假设landmarks是(n, 2)的数组，包含脸部轮廓点
        for i, point in enumerate(face_landmarks):
            cx, cy = point
            radius = min(width, height) * 0.15
            
            # 计算每个点到关键点的距离
            dx = map_x - cx
            dy = map_y - cy
            dist = np.sqrt(dx**2 + dy**2)
            
            # 创建影响区域（高斯权重）
            weight = np.exp(-(dist**2) / (2 * radius**2))
            
            # 向中心收缩
            shrink_amount = slim_factor * radius * 0.3
            direction_x = -dx / (dist + 1e-6) * shrink_amount
            direction_y = -dy / (dist + 1e-6) * shrink_amount
            
            map_x = map_x + direction_x * weight
            map_y = map_y + direction_y * weight
        
        # 应用重映射 - OpenCV remap 需要 float32 类型的 map_x 和 map_y
        map_x = map_x.astype(np.float32)
        map_y = map_y.astype(np.float32)
        result = cv2.remap(image, map_x, map_y, cv2.INTER_LINEAR, 
                          borderMode=cv2.BORDER_REFLECT)
        
        return result
    
    def apply_eye_enlarge(self, image: np.ndarray,
                          left_eye_pos: Optional[Tuple[int, int]] = None,
                          right_eye_pos: Optional[Tuple[int, int]] = None,
                          eye_radius: int = 30) -> np.ndarray:
        """
        大眼功能 - 放大眼睛区域
        需要提供眼睛位置坐标
        """
        if self.eye_enlarge_strength <= 0:
            return image
            
        result = image.copy()
        height, width = result.shape[:2]
        
        # 如果未提供位置，使用默认位置
        if left_eye_pos is None:
            left_eye_pos = (int(width * 0.35), int(height * 0.4))
        if right_eye_pos is None:
            right_eye_pos = (int(width * 0.65), int(height * 0.4))
        
        enlarge_factor = 1 + (self.eye_enlarge_strength / 100) * 0.4  # 最大放大40%
        
        for eye_center in [left_eye_pos, right_eye_pos]:
            cx, cy = eye_center
            
            # 创建局部放大映射
            y, x = np.ogrid[:height, :width]
            dx = x - cx
            dy = y - cy
            dist = np.sqrt(dx**2 + dy**2)
            
            # 影响半径
            radius = eye_radius * enlarge_factor
            
            # 创建平滑过渡的放大效果
            mask = np.zeros((height, width), dtype=np.float32)
            mask[dist < radius] = 1
            
            # 应用径向放大
            scale = np.ones((height, width), dtype=np.float32)
            influence = np.maximum(0, 1 - dist / radius)
            influence = influence ** 2
            scale = 1 + (enlarge_factor - 1) * influence
            
            # 计算新的坐标映射
            new_x = cx + dx / scale
            new_y = cy + dy / scale
            
            # 只在眼睛区域应用
            map_x = np.where(dist < radius, new_x, np.arange(width))
            map_y = np.where(dist < radius, new_y, np.repeat(np.arange(height).reshape(-1, 1), width, axis=1))
            
            map_x = map_x.astype(np.float32)
            map_y = map_y.astype(np.float32)
            
            # 应用重映射
            eye_region = cv2.remap(image, map_x, map_y, cv2.INTER_LINEAR,
                                  borderMode=cv2.BORDER_REFLECT)
            
            # 混合结果 - 使用逐通道混合
            mask_3ch = np.stack([mask] * 3, axis=2)
            alpha = self.eye_enlarge_strength / 100
            blend_mask = mask_3ch * alpha
            result = result * (1 - blend_mask) + eye_region * blend_mask
            result = np.clip(result, 0, 255).astype(np.uint8)
        
        return result
    
    def process(self, image: np.ndarray, 
                face_landmarks: Optional[np.ndarray] = None,
                left_eye_pos: Optional[Tuple[int, int]] = None,
                right_eye_pos: Optional[Tuple[int, int]] = None,
                left_cheek_pos: Optional[Tuple[int, int]] = None,
                right_cheek_pos: Optional[Tuple[int, int]] = None) -> np.ndarray:
        """
        综合处理函数 - 按顺序应用所有启用的美颜效果
        
        参数:
            image: 输入图像 (BGR格式)
            face_landmarks: 人脸关键点 (n, 2) 数组
            left_eye_pos: 左眼中心坐标 (x, y)
            right_eye_pos: 右眼中心坐标 (x, y)
            left_cheek_pos: 左脸颊坐标 (x, y)
            right_cheek_pos: 右脸颊坐标 (x, y)
            
        返回:
            处理后的图像
        """
        result = image.copy()
        
        # 1. 磨皮
        if self.skin_smooth_strength > 0:
            result = self.apply_skin_smooth(result)
        
        # 2. 美白
        if self.whiten_strength > 0:
            result = self.apply_whiten(result)
        
        # 3. 红润
        if self.blush_strength > 0:
            result = self.apply_blush(result, left_cheek_pos, right_cheek_pos)
        
        # 4. 瘦脸
        if self.face_slim_strength > 0 and face_landmarks is not None:
            result = self.apply_face_slim(result, face_landmarks)
        
        # 5. 大眼
        if self.eye_enlarge_strength > 0:
            result = self.apply_eye_enlarge(result, left_eye_pos, right_eye_pos)
        
        return result


# 便捷函数
def create_beauty_filter() -> BeautyFilter:
    """创建美颜滤镜实例"""
    return BeautyFilter()


def apply_beauty_effects(image: np.ndarray,
                        skin_smooth: float = 0,
                        whiten: float = 0,
                        blush: float = 0,
                        face_slim: float = 0,
                        eye_enlarge: float = 0,
                        **kwargs) -> np.ndarray:
    """
    一键应用美颜效果的便捷函数
    
    参数:
        image: 输入图像
        skin_smooth: 磨皮强度 (0-100)
        whiten: 美白强度 (0-100)
        blush: 红润强度 (0-100)
        face_slim: 瘦脸强度 (0-100)
        eye_enlarge: 大眼强度 (0-100)
        **kwargs: 其他位置参数（眼睛、脸颊坐标等）
    
    返回:
        处理后的图像
    """
    filter = BeautyFilter()
    filter.set_skin_smooth(skin_smooth)
    filter.set_whiten(whiten)
    filter.set_blush(blush)
    filter.set_face_slim(face_slim)
    filter.set_eye_enlarge(eye_enlarge)
    
    return filter.process(image, **kwargs)
