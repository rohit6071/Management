from django.db import models
from project.models import Project
from user.models import User


# Create your models here.

class Task(models.Model):
    status_assigned = "Assigned"
    status_in_progress = "In_Progress"
    status_submitted = "Submitted"
    status_completed = "Completed"
    status_rejected = "Rejected"

    status_choice = [(status_assigned,"Assigned"),(status_in_progress,"In_Progress"),
                     (status_submitted,"Submitted"),(status_completed,"Completed"),
                     (status_rejected),"Rejected"]
    
    priority_low = "Low"
    priority_medium = "Medium"
    priority_high = "High"

    priority_choice = [(priority_low,"Low"),(priority_medium,"Medium"),(priority_high,"High")]

    projects = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    assigned_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null= True,
        related_name="assign_tasks"
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="tasks"
        )
    
    priority = models.CharField(
        max_length=20,
        choices=priority_choice,
        default=priority_medium
    )

    deadline = models.DateField(null=True,blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}"
