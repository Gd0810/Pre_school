from django.urls import path
from .import views


urlpatterns = [
    
      path("", views.index, name="index" ),
      path("base", views.base, name="base"),
      path("contact",views.contact,name="contact"),
      path("about/",views.about,name="about"),
      path('form/', views.form_view, name='form_view'),
      path('teacher-form/', views.teacher_form_view, name='teacher_form'),
      path("main-classes/", views.mclasses, name="main_classes"),  # Main Classes list view
      path("main-classes/<int:main_class_id>/", views.subclasses_view, name="main_class_detail"),  # Single Main Class with its SubClasses
      path("sub-classes/<int:main_class_id>/", views.subclasses_view, name="sub_classes"),
      path("detail/<int:subclass_id>", views.subclass_detail, name="detail"),

]