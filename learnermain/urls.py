"""
URL configuration for learner_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from learnermain import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/',views.about, name="about"),
    path('blog-details/',views.blog_details, name="blog-details"),
    path('blog/',views.blog, name="blog"),
    path('contact/',views.contact, name="contact"),
    path('course-details/',views.course_details, name="course-details"),
    path('courses/',views.courses, name="courses"),
    path('enroll/',views.enroll, name="enroll"),
    path('events/',views.events, name="events"),
    path('index/',views.index, name="index"),
    path('instructor-profile/',views.instructor_profile, name="instructor-profile"),
    path('instructors/',views.instructors, name="instructors"),
    path('pricing/',views.pricing, name="pricing"),
    path('privacy/',views.privacy, name="privacy"),
    path('s404/',views.s404, name="s404"),
    path('starter-page/',views.starter_page, name="starter-page"),
    path('terms/',views.terms, name="terms"),
   
    
]
