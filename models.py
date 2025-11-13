from django.core.exceptions import ValidationError
# from django.db import models  # ✅ This is required

# class Task(models.Model):
#     name = models.CharField(max_length=100, null=False)
#     email = models.EmailField(unique=True, null=False)
#     age = models.IntegerField()

#     class Meta:
#         db_table = 'task'

#     def clean(self):
#         if self.age < 0:
#             raise ValidationError("Age cannot be negative")
# from django.db import models

# class Task(models.Model):
#     id = models.AutoField(primary_key=True)  # match your table's PK
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     completed = models.BooleanField(default=False)
#     created_at = models.DateTimeField()

#     class Meta:
#         db_table = 'task'     # exact name of your existing table
#         managed = False       # Django will NOT try to create or modify it

#     def __str__(self):
#         return self.title
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

