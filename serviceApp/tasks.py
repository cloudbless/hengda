from celery import shared_task 
import cv2
import os
import numpy as np
from django.conf import settings
from django.core.files.base import ContentFile
from .models import FaceDetectResult  # 导入你的持久化模型

@shared_task
def face_detect_task(record_id):
    """
    异步人脸检测任务
    :param record_id: FaceDetectResult 模型的 ID
    """
    try:
        # 1. 获取数据库记录
        record = FaceDetectResult.objects.get(id=record_id)
        
        # 2. 读取原始图片路径 (使用 record.original_img.path)
        img_path = record.original_img.path
        # 注意：如果使用 OpenCV 读取中文路径可能会报错，这里使用 imdecode 兼容性更好
        img = cv2.imdecode(np.fromfile(img_path, dtype=np.uint8), cv2.IMREAD_COLOR)
        
        if img is None:
            return {'status': 'error', 'msg': '无法读取图片'}

        # 3. 加载级联分类器
        casc_path = os.path.join(settings.BASE_DIR, 'serviceApp', 'haarcascade_frontalface_default.xml')
        face_cascade = cv2.CascadeClassifier(casc_path)
        
        # 4. 执行检测逻辑
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1, 
            minNeighbors=5, 
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # 5. 在图上画框 (绿色框)
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # 6. 将处理后的图片保存回数据库
        # 将 OpenCV 的图像矩阵编码为 jpg 格式
        ret, buffer = cv2.imencode('.jpg', img)
        if ret:
            # 创建 ContentFile 并保存到 processed_img 字段
            content = ContentFile(buffer.tobytes())
            result_filename = f"result_{os.path.basename(img_path)}"
            
            # save=True 会自动更新数据库 record 并保存文件到 face/processed/ 目录
            record.processed_img.save(result_filename, content, save=True)
            
            return {
                'status': 'success', 
                'record_id': record_id, 
                'face_num': len(faces)
            }
        
    except FaceDetectResult.DoesNotExist:
        return {'status': 'error', 'msg': '记录不存在'}
    except Exception as e:
        return {'status': 'error', 'msg': str(e)}

    return {'status': 'error', 'msg': '处理失败'}