from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Topic(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self) -> str:
        return self.name
class Room(models.Model):
    host = models.ForeignKey(User,on_delete=models.SET_NULL,null = True)
    topic = models.ForeignKey(Topic, on_delete=models.SET_NULL,null = True)
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=300,null=True,blank=True)
    participant = models.ManyToManyField(User,related_name='participant', blank=True)
    update = models.DateTimeField(auto_now=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    #make the new one first one
    class Meta:
        ordering= ['-update','-createdAt']
    def __str__(self) :
        return str(self.name)
class Message(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    room = models.ForeignKey(Room,on_delete=models.CASCADE)
    body = models.TextField()
    update = models.DateTimeField(auto_now=True)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.body[0:50]