from django.shortcuts import render,redirect
from .forms import CompressImageForm
from PIL import Image
import io
# Create your views here.
def compress(request):
    user=request.user
    if request.method== 'POST':
        form=CompressImageForm(request.POST,request.FILES)
        if form.is_valid():
            original_img=form.cleaned_data['original_img']
            quality=form.cleaned_data['quality']
            compressed_image=form.save(commit=False)
            #perform compression
            img=Image.open(original_img)
            # image binary data:
            buffer=io.BytesIO()
            # print('buffer=>',buffer.getvalue())
            img.save(buffer,format='JPEG',quality=quality)
            buffer.seek(0)
            compressed_image.compressed_img.save(f'compressed_{original_img}',buffer)
            return redirect('compress')
    else:

        form= CompressImageForm()
        context={'form':form}
        return render(request,'image_compression/compress.html',context)
    