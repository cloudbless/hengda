from django.db import models
import django.utils.timezone as timezone
 
class Doc(models.Model):
    title = models.CharField(max_length=250, verbose_name='资料名称')
    file = models.FileField(upload_to='Service/',
                            blank=True,
                            verbose_name='文件资料')
    publishDate = models.DateTimeField(max_length=20,
                                       default=timezone.now,
                                       verbose_name='发布时间')
 
    def __str__(self):
        return self.title
 
    class Meta:
        ordering = ['-publishDate']
        verbose_name = "资料"
        verbose_name_plural = verbose_name
class FaceDetectResult(models.Model):
    original_img = models.ImageField(upload_to='face/origin/', verbose_name='原图')
    processed_img = models.ImageField(upload_to='face/processed/', verbose_name='处理图')
    created_time = models.DateTimeField(auto_now_add=True, verbose_name='检测时间')

    class Meta:
        verbose_name = '人脸检测记录'
        verbose_name_plural = verbose_name