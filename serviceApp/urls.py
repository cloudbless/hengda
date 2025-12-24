from django.urls import path
from . import views

app_name = 'serviceApp'

urlpatterns = [
    path('download/', views.download, name='download'),
    path('getDoc/<int:id>/', views.getDoc, name='getDoc'),
    path('platform/', views.platform, name='platform'),
    
    # 修正这一行：确保 views 后面的名字在 views.py 中能找到
    path('facedetectDemo/', views.facedetectDemo, name='facedetectDemo'), 
    
    # 新增的异步结果查询路由
    path('get_detect_result/<int:record_id>/', views.get_detect_result, name='get_detect_result'),
]