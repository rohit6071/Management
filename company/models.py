from django.db import models


# Create your models here.

class Company(models.Model):
    # owner_name = models.CharField(max_length=50)
    # phone = models.IntegerField(max_length=10,unique=True)
    # email = models.EmailField(max_length=30,unique=True)
    # password = models.CharField(max_length=50)
    # website = models.URLField(max_length=200,blank=True)
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)
    domain = models.CharField(max_length=200,blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
# class User(AbstractUser):
#     role_admin = "Admin"
#     role_team_lead = "Team_Lead"
#     role_employee = "Employee"
#     role_choice = [(role_admin,"Admin"),(role_team_lead,"Team_Lead"),(role_employee,"Employee")]

#     company = models.ForeignKey(
#         Company,
#         on_delete=models.CASCADE,
#         related_name="users"
#     )

#     role = models.CharField(
#         max_length=20,
#         choices=role_choice,
#         default=role_employee
#     )

#    # is_active = models.BooleanField(default=True) already in abstractUser and already status is true

#     def __str__(self):
#         return f"{self.username} and {self.role}"
    



    
