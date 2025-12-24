# 修改前：from hengDaProject.celery import Celery (这是错误的，指向了自身)
# 修改后：
from __future__ import absolute_import, unicode_literals
import os
from celery import Celery  # 这里的 celery 必须指向官方库

# 设置 Django 默认配置模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hengDaProject.settings')

app = Celery('hengDaProject')

# 使用 Django 的 settings 文件配置 Celery
app.config_from_object('django.conf:settings', namespace='CELERY')

# 自动发现各 app 下的 tasks.py
app.autodiscover_tasks()