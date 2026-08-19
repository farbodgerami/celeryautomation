from django.shortcuts import render,redirect
from .forms import CompressImageForm
from PIL import Image
import io
 
def compress(request):
    """
        Handle image compression requests.
    
        This view processes both GET and POST requests. For POST requests, it
        validates the uploaded image and compression quality using
        CompressImageForm, compresses the image to JPEG format using Pillow,
        saves the compressed image to the model, and redirects back to the
        compression page. For GET requests, it displays an empty compression
        form.
    
        Args:
            request (HttpRequest): The HTTP request object containing the
                uploaded image and compression settings.
    
        Returns:
            HttpResponse: Renders the compression form for GET requests.
            HttpResponseRedirect: Redirects to the compression page after a
                successful image compression.
    """

    if request.method== 'POST':
        form=CompressImageForm(request.POST,request.FILES)
        if form.is_valid():
            original_img=form.cleaned_data['original_img']
            quality=form.cleaned_data['quality']
            compressed_image=form.save(commit=False)
            
            img=Image.open(original_img)
   
            buffer=io.BytesIO()
           
            img.save(buffer,format='JPEG',quality=quality)
            buffer.seek(0)
            compressed_image.compressed_img.save(f'compressed_{original_img}',buffer)
            return redirect('compress')
    else:

        form= CompressImageForm()
        context={'form':form}
        return render(request,'image_compression/compress.html',context)
    