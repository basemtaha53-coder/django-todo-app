
# Create your views here.

from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from .models import Course, Lesson, Todo
from .forms import NewTodoForm

# ----------------- COURSE VIEWS -----------------
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    lessons = course.lessons.all().order_by('order')
    return render(request, 'courses/course_detail.html', {'course': course, 'lessons': lessons})

def lesson_detail(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk)
    return render(request, 'courses/lesson_detail.html', {'lesson': lesson})

# ----------------- TODO VIEWS -----------------
def index(request):
    return render(request, "index.html")

class Todocreateview(CreateView):
    model = Todo
    form_class = NewTodoForm
    template_name = 'new_todo.html'
    success_url = reverse_lazy('all_todos')

class TodoListView(ListView):
    model = Todo
    paginate_by = 3
    template_name = 'all_todos.html'

class TodoDetailView(DetailView):
    model = Todo
    template_name = 'todo_detail.html'

class TodoUpdate(UpdateView):
    model = Todo
    fields = ['text']
    template_name = 'update_todo.html'
    success_url = reverse_lazy('all_todos')

class TodoDelete(DeleteView):
    model = Todo
    template_name = 'delete_todo.html'
    success_url = reverse_lazy('all_todos')
