from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Category, Student

class CategoryListView(ListView): #Get
    model = Category
    template_name = 'students/category_list.html'

class CategoryCreateView(CreateView): #Post
    model = Category
    template_name = 'students/category_form.html'
    success_url = reverse_lazy('category-list')

class CategoryUpdateView(UpdateView): #Put
    model = Category
    template_name = 'students/category_form.html'
    success_url = reverse_lazy('category-list')


class CategoryDeleteView(DeleteView): #Delete
    model = Category
    template_name = 'students/students_confirm_delete.html'


class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'

class StudentCreateView(CreateView):
    model = Student
    fields = ['full_name', 'birth_date', 'photo', 'category']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

class StudentUpdateView(UpdateView):
    model = Student
    fields = ['full_name', 'birth_date', 'photo', 'category']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
