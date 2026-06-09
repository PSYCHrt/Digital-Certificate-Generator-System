from django.shortcuts import render,redirect,get_object_or_404

from .models import Certificate

from .forms import CertificateForm


def home(request):
    return render(request,'home.html')


def add_certificate(request):

    form = CertificateForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('list')

    return render(request,'add.html',{'form':form})


def certificate_list(request):

    certificates = Certificate.objects.all()

    return render(request,'list.html',
                 {'certificates':certificates})


def edit_certificate(request,id):

    certificate = get_object_or_404(Certificate,id=id)

    form = CertificateForm(
        request.POST or None,
        instance=certificate
    )

    if form.is_valid():
        form.save()
        return redirect('list')

    return render(request,'edit.html',
                  {'form':form})


def delete_certificate(request,id):

    certificate = get_object_or_404(
        Certificate,
        id=id
    )

    certificate.delete()

    return redirect('list')
def certificate_view(request,id):

    certificate = get_object_or_404(
        Certificate,
        id=id
    )

    return render(
        request,
        'certificate.html',
        {'certificate':certificate}
    )
def certificate_view(request, id):

    certificate = get_object_or_404(
        Certificate,
        id=id
    )

    return render(
        request,
        'certificate.html',
        {'certificate': certificate}
    )