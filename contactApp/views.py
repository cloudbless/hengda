from django.shortcuts import render
from .models import Ad
from .forms import ResumeForm, AdvisoryForm  # 确保导入了这两个 Form

# 1. 欢迎咨询（留言板）视图
def contact(request):
    if request.method == 'POST':
        form = AdvisoryForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html', {
                'active_menu': 'contact',
                'sub_menu': 'mycontact',
            })
        else:
            # 如果校验失败（如验证码错误），form 对象会携带错误信息返回页面
            # 可以在这里打印一下调试：print(form.errors)
            pass
    else:
        form = AdvisoryForm()
    
    return render(request, 'contact.html', {
        'active_menu': 'contact',
        'sub_menu': 'mycontact',
        'form': form,  # 将包含错误信息的表单传回前端
    })

# 2. 加入恒达（人才招聘）视图
def recruit(request):
    AdList = Ad.objects.all().order_by('-publishDate')
    if request.method == 'POST':
        # 如果你也给 ResumeForm 加上了验证码，逻辑是一样的
        resumeForm = ResumeForm(data=request.POST, files=request.FILES)
        if resumeForm.is_valid():
            resumeForm.save()
            return render(request, 'success.html', {
                'active_menu': 'contactus',
                'sub_menu': 'recruit',
            })
    else:
        resumeForm = ResumeForm()
        
    return render(request, 'recruit.html', {
        'active_menu': 'contactus',
        'sub_menu': 'recruit',
        'AdList': AdList,
        'resumeForm': resumeForm,
    })