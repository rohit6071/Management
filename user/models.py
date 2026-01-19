from django.db import models
from django.contrib.auth.models import AbstractUser
from company.models import Company

# Create your models here.

class User(AbstractUser):
    role_admin = "Admin"
    role_team_lead = "Team_Lead"
    role_employee = "Employee"
    role_choice = [(role_admin,"Admin"),(role_team_lead,"Team_Lead"),(role_employee,"Employee")]

    company = models.ForeignKey(
    Company,
    on_delete=models.CASCADE,
    related_name="users",
    null=True,        
    blank=True        
    )

    role = models.CharField(    
        max_length=20,
        choices=role_choice,
        default=role_employee
    )

   # is_active = models.BooleanField(default=True) already in abstractUser and already status is true

    def __str__(self):
        return f"{self.username} and {self.role}"
    
