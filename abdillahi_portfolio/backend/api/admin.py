from django.contrib import admin
from .models import About, Skill, Project, Message, Qualification

admin.site.register(About)
admin.site.register(Skill)

admin.site.register(Qualification)
admin.site.register(Project)
admin.site.register(Message)