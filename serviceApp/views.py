from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, StreamingHttpResponse
from .models import Doc, FaceDetectResult  # 使用你定义的 FaceDetectResult
from .tasks import face_detect_task        # 假设你的 Celery 任务名为 face_detect_task
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
import os

# --- 资料下载逻辑 ---
def read_file(file_name, size):
    with open(file_name, mode='rb') as fp:
        while True:
            c = fp.read(size)
            if c: yield c
            else: break

def getDoc(request, id):
    doc = get_object_or_404(Doc, id=id)
    # 修正路径拼接逻辑
    filepath = os.path.join(os.getcwd(), 'media', str(doc.file))
    response = StreamingHttpResponse(read_file(filepath, 512))
    response['Content-Type'] = 'application/octet-stream'
    filename = os.path.basename(str(doc.file))
    response['Content-Disposition'] = 'attachment;filename="{}"'.format(filename)
    return response

def download(request):
    doc_list = Doc.objects.all().order_by('-publishDate')
    p = Paginator(doc_list, 5)
    page = request.GET.get('page', 1)
    page_obj = p.get_page(page)
    return render(request, 'docList.html', {
        'newName': '资料下载',
        'active_menu': 'service',
        'sub_menu': 'download',
        'docList': page_obj,
    })

# --- 人工智能平台逻辑 ---
def platform(request):
    return render(request, 'platform.html', {
        'newName': '人工智能开放平台',
        'active_menu': 'service',
        'sub_menu': 'platform',
    })

# --- 重构的人脸识别 (异步处理 + 结果持久化) ---

@csrf_exempt
def facedetectDemo(request):
    """
    接收上传图片，存入 FaceDetectResult，并触发异步任务
    """
    if request.method == "POST":
        if request.FILES.get('image'):
            # 1. 持久化：保存原始图片
            record = FaceDetectResult.objects.create(
                original_img=request.FILES['image']
            )
            
            # 2. 异步化：将 record_id 传给任务，delay 不会阻塞
            face_detect_task.delay(record.id)
            
            # 3. 立即返回 ID 供前端查询
            return JsonResponse({
                "status": "processing",
                "record_id": record.id,
                "msg": "识别任务已启动"
            })
            
    return JsonResponse({"status": "error", "msg": "请求无效"}, status=400)

def get_detect_result(request, record_id):
    """
    前端轮询此接口获取处理后的图片
    """
    record = get_object_or_404(FaceDetectResult, id=record_id)
    
    # 检查 processed_img 是否已经由 Celery 任务生成并保存
    if record.processed_img:
        return JsonResponse({
            "status": "done",
            "processed_url": record.processed_img.url,
            "created_time": record.created_time.strftime('%Y-%m-%d %H:%M:%S')
        })
    else:
        return JsonResponse({
            "status": "working",
            "msg": "AI 正在计算..."
        })