from django.db import models

# Create your models here.

class MainClass(models.Model):
    main_image = models.ImageField(upload_to='main_images/', blank=True, null=True, verbose_name="main Image")
    name = models.CharField(max_length=255, unique=True, verbose_name="Main Class Name")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class SubClass(models.Model):
    main_class = models.ForeignKey(MainClass, related_name="subclasses", on_delete=models.CASCADE, verbose_name="Related Main Class")
    title = models.CharField(max_length=255, verbose_name="Subclass Title")
    description = models.TextField(blank=True, null=True, verbose_name="Subclass Description")
    image = models.ImageField(upload_to='subclass_images/', blank=True, null=True, verbose_name="Subclass Image")
    teacher_name = models.CharField(max_length=255, verbose_name="Teacher Name")
    teacher_image = models.ImageField(upload_to='teacher_images/', blank=True, null=True, verbose_name="Teacher Image")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class About(models.Model):
    top_head = models.CharField(max_length=225, verbose_name="top_head")
    top_img = models.ImageField(upload_to="about_img/", blank=True , null=True, verbose_name="top_img")
    c_head = models.CharField(max_length=225, verbose_name="c_name")
    c_content = models.TextField( verbose_name="c_content")
    ceo_img = models.ImageField(upload_to="about_img/", blank=True, null=True,verbose_name="ceo_img" )
    ceo_name = models.CharField(max_length=225, verbose_name="ceo_name")
    c_img1 = models.ImageField(upload_to="about_img/", blank=True , null=True, verbose_name="c_img1")
    c_img2 = models.ImageField(upload_to="about_img/", blank=True , null=True, verbose_name="c_img2")
    c_img3 = models.ImageField(upload_to="about_img/", blank=True , null=True, verbose_name="c_img3")
    b_teacher = models.ImageField(upload_to="about_img/", blank=True, null=True, verbose_name="b_teacher")
    b_teacher_head = models.CharField(max_length=225,verbose_name="b_teacher_head")
    b_teacher_content = models.TextField(verbose_name=" b_teacher_content")
    
    def __str__(self):
        return self.top_head
    
class About_T(models.Model):
    p_teacher_img = models.ImageField(upload_to="about_img/", blank=True ,null=True, verbose_name="p_teacher_img")
    p_teacher_name = models.CharField(max_length=225,verbose_name="p_teacher_name")
    p_teacher_dep = models.CharField(max_length=225, verbose_name="p_teacher_dep") 
    
    def __str__(self):
        return self.p_teacher_img  
    

class Teacher_Form(models.Model):
    Name = models.CharField(max_length=225, verbose_name="Professor Name")
    Fathername = models.CharField(max_length=225, verbose_name="Father Name")
    Email = models.EmailField(verbose_name="Professor email")
    Phone = models.CharField(max_length=15,verbose_name="Mobil Number")
    Qualification = models.CharField(max_length=225, verbose_name="Professor Qualification")
    Additional_notes = models.TextField(verbose_name="Why Message")
    
    def __str__(self):
        return self.Name         
    
class ADD(models.Model):
    addimg = models.ImageField(upload_to="add_img/", blank=True ,null=True, verbose_name="Add images")
    
    def __str__(self):
        return str(self.addimg.url) if self.addimg else "No image"       
