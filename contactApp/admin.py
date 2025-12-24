from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Ad, Resume, Advisory  # 确保导入了新模型 Advisory

# 1. 招聘岗位管理
@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'publishDate')
    search_fields = ('title',)

# 2. 简历管理（保留了你原有的照片预览逻辑）
@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'personID', 'birth', 'edu', 'school',
                    'major', 'position', 'image_data')
    # 增加右侧筛选和搜索，方便HR处理
    list_filter = ('status', 'edu', 'position')
    search_fields = ('name', 'personID', 'school')

    def image_data(self, obj):
        if obj.photo:
            return mark_safe(u'<img src="%s" width="120px" />' % obj.photo.url)
        return u'无照片'

    image_data.short_description = u'个人照片'

# 3. 新增：用户留言管理
@admin.register(Advisory)
class AdvisoryAdmin(admin.ModelAdmin):
    # 后台列表展示：姓名、电话、邮箱、提交时间
    list_display = ('name', 'phone', 'email', 'created_time')
    # 按时间筛选
    list_filter = ('created_time',)
    # 支持模糊搜索
    search_fields = ('name', 'phone', 'email', 'content')
    # 留言通常只读，防止管理员误改内容
    readonly_fields = ('created_time',)