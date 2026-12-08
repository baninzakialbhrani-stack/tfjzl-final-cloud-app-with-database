from django.contrib import admin
# Import all seven model classes
from .models import Course, Lesson, Instructor, Learner, Question, Choice, Submission


# Shows choices inside the question page
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 2


# Shows questions inside the course page
class QuestionInline(admin.StackedInline):
    model = Question
    extra = 2


# Shows lessons inside the course page
class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 5


# Course admin: lessons and questions can be added from the course page
class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline, QuestionInline]
    list_display = ('name', 'pub_date')
    list_filter = ['pub_date']
    search_fields = ['name', 'description']


# Question admin: choices can be added from the question page
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'course', 'grade']


# Lesson admin
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order']


admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
