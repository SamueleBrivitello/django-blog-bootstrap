from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin #importiamo il notepad
from .models import Post #importiamo il nostro modello




#creazione i campi da inserire per il filtra data ecc 
class PostAdmin(SummernoteModelAdmin):
    summernote_fields = ('content',)  # campo da editare con Summernote

    list_display = ('title','slug','status','created_on')
    list_filter = ("status",)
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug':('title',)} 


# Register your models here.
admin.site.register(Post,PostAdmin)

