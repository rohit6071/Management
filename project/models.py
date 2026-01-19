from django.db import models
from company.models import Company
from user.models import User

# Create your models here.

class Project(models.Model):
    status_planned = "Planned"
    status_active = "Active"
    status_completed = "Completed"

    status_choice = [(status_planned,"Planned"),(status_active,"Active"),(status_completed,"Completed")]

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="projects"
    )

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_projects"
        )
    
    status = models.CharField(
        max_length=20,
        choices=status_choice,
        default=status_planned
    )

    start_date = models.DateField(null=True,blank=True)
    end_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}"


