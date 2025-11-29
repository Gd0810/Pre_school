from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import MainClass, SubClass, About, About_T, Teacher_Form, ADD
from django.shortcuts import render, get_object_or_404
# from .models import SubClass

# Create your views here.



def index(request):
    return render(request,"index.html")

def base(request):
    adds = ADD.objects.all()
    return render(request,"base.html", {"adds":adds})

def contact(request):
    return render(request,"contact.html")

def teacher_form(request):
    return render(request,"teacher_form.html")

def about(request):
    aboutus = About.objects.all()
    about_t = About_T.objects.all()
    return render(request,"about.html",{"aboutus":aboutus , "about_t":about_t})



def mclasses(request):
    main_classes = MainClass.objects.all()  # Fetch all MainClass entries
    return render(request, "mclasses.html", {"main_classes": main_classes})



def subclasses_view(request, main_class_id):
    main_class = get_object_or_404(MainClass, id=main_class_id)
    subclasses = SubClass.objects.filter(main_class=main_class)
    return render(request, 'classes.html', {
        'main_class': main_class,
        'subclasses': subclasses,
    })


def subclass_detail(request, subclass_id):
    # Get the requested subclass
    subclass = get_object_or_404(SubClass, id=subclass_id)
    # Get related subclasses under the same MainClass, excluding the current subclass
    related_subclasses = SubClass.objects.filter(main_class=subclass.main_class).exclude(id=subclass_id)
    
    context = {
        'subclass': subclass,
        'related_subclasses': related_subclasses
    }
    return render(request, 'detail.html', context)



def teacher_form_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        fathername = request.POST.get('fathername')
        gmail = request.POST.get('gmail')
        phoneNumber = request.POST.get('phoneNumber')
        qualification = request.POST.get('qualification')
        message = request.POST.get('message')

        # Save the data to the database
        Teacher_Form.objects.create(
            Name=name,
            Fathername=fathername,
            Email=gmail,
            Phone=phoneNumber,
            Qualification=qualification,
            Additional_notes=message,
        )
        return redirect('teacher_form')  # Redirect back to the form page after submission

    return render(request, 'teacher_form.html')



def form_view(request):
    if request.method == 'POST':
        # Retrieve form data
        gurdian_name = request.POST.get('gname', '').strip()
        gurdian_email = request.POST.get('gmail', '').strip()
        mobile_number = request.POST.get('mobilnumber', '').strip()
        child_name = request.POST.get('childname', '').strip()
        message = request.POST.get('message', '').strip()

        # Validate the fields
        errors = []

        if not gurdian_name:
            errors.append("Guardian Name is required.")
        if not gurdian_email:
            errors.append("Guardian Email is required.")
        else:
            try:
                validate_email(gurdian_email)
            except ValidationError:
                errors.append("Invalid email format.")
        if not mobile_number or len(mobile_number) < 10:
            errors.append("A valid mobile number is required.")
        if not child_name:
            errors.append("Child Name is required.")

        if errors:
            return JsonResponse({"status": "error", "message": errors})

        # Format the email content
        email_content = f"""
        Guardian Name: {gurdian_name}
        Guardian Email: {gurdian_email}
        Mobile Number: {mobile_number}
        Child Name: {child_name}
        Message: {message}
        """

        # Send email
        try:
            send_mail(
                subject="Form Submission Details",
                message=email_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['giridharanredbackit@gmail.com'],
                fail_silently=False,
            )
            return JsonResponse({"status": "success", "message": "Email sent successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": f"Failed to send email: {e}"})

    return render(request, 'form_template.html')