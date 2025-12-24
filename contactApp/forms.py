from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ('name', 'sex', 'personID', 'email', 'birth', 'edu', 'school',
                  'major', 'experience', 'position', 'photo')
        sex_list = (
            ('男', '男'),
            ('女', '女'),
        )
        edu_list = (
            ('大专', '大专'),
            ('本科', '本科'),
            ('硕士', '硕士'),
            ('博士', '博士'),
            ('其它', '其它'),
        )
        widgets = {
            'sex': forms.Select(choices=sex_list),
            'edu': forms.Select(choices=edu_list),
            'photo': forms.FileInput(),
        }

from django import forms
from .models import Advisory
from captcha.fields import CaptchaField

class AdvisoryForm(forms.ModelForm):
    captcha = CaptchaField(label='验证码')

    def __init__(self, *args, **kwargs):
        super(AdvisoryForm, self).__init__(*args, **kwargs)
        # 循环为每个字段添加 Bootstrap 的 form-control 类
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

    class Meta:
        model = Advisory
        fields = ['name', 'phone', 'email', 'content', 'captcha']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3}),
        }