from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField
from imagekit.models import ImageSpecField
from imagekit.processors import ResizeToFit, ResizeToFill
from django.conf import settings

# -------Header--------
class Header(models.Model):
    logo = models.ImageField(upload_to='logo/', blank=True, null=True)

    # auto-generated thumbnail for header navigation (keeps aspect ratio, max width 240)
    logo_thumbnail = ImageSpecField(
        source='logo',
        processors=[ResizeToFit(240)],   # limit width to 240px (adjust as needed)
        format='PNG',
        options={'quality': 85}
    )

    texthtml1 = models.CharField(max_length=200, blank=True)
    texthtml2 = models.CharField(max_length=200, blank=True)
    texthtml3 = models.CharField(max_length=200, blank=True)
    texthtml4 = models.CharField(max_length=200, blank=True)
    texthtml5 = models.CharField(max_length=200, blank=True)
    signuptext = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return "Header Configuration"
    
# -------Main banner--------
class Main_banner(models.Model):
    Title=models.CharField(max_length=200, blank=True)
    ptext=models.TextField()
    buttontext1=models.CharField(max_length=200, blank=True)
    buttontext2=models.CharField(max_length=200, blank=True)
    Image=models.ImageField(upload_to='Img/', blank=True, null=True)
#-------ServiceItems-----------
class Service(models.Model):
    Title = models.CharField(max_length=120)
    Titleblue = models.CharField(max_length=120, default="Uxaki")
    pcontent=RichTextField(null=True)
    lineimg=models.ImageField(upload_to='Img/', blank=True, null=True)

    def __str__(self):
        return "Service"
    
class Serviceblock(models.Model):
    h4text1=models.CharField(max_length=120)
    ptext1=models.TextField()
    h4text2=models.CharField(max_length=120)
    ptext2=models.TextField()
    h4text3=models.CharField(max_length=120)
    ptext3=models.TextField()
    linktext3 = models.CharField(max_length=100)
    linkurl3 = models.URLField(default="https://paypal.me/templatemo")
    h4text4=models.CharField(max_length=120)
    ptext4=models.TextField()
    buttontext=models.CharField(max_length=120)
#----------------About Section---------------
class About_Section(models.Model):
    Title = models.CharField(max_length=120)
    Titleblue = models.CharField(max_length=120)
    pmaintext1=models.TextField()
    pmaintext2=models.TextField()
    mainboxtext1=models.CharField(max_length=120)
    pboxtext1=models.CharField(max_length=120)
    mainboxtext2=models.CharField(max_length=120)
    pboxtext2=models.CharField(max_length=120)
    mainboxtext3=models.CharField(max_length=120)
    pboxtext3=models.CharField(max_length=120)
    mainboxtext4=models.CharField(max_length=120)
    pboxtext4=models.CharField(max_length=120)
    buttontext=models.CharField(max_length=120)
    spantext=models.CharField(max_length=120)
    Image=models.ImageField(upload_to='Img/', blank=True, null=True)
    lineimg=models.ImageField(upload_to='Img/', blank=True, null=True)
#----------------Clients section--------------
class Clients_Section(models.Model):
    Title = models.CharField(max_length=120)
    Titleblue = models.CharField(max_length=120)
    pmaintext=models.TextField()
    lineimg=models.ImageField(upload_to='Img/', blank=True, null=True)
    Commentimg=models.ImageField(upload_to='Img/', blank=True, null=True)

class ClientReview(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True)
    name = models.CharField(max_length=120)   # fallback/display name
    date = models.DateField(default=timezone.now)
    category = models.CharField(max_length=120, blank=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0)
    position = models.CharField(max_length=120, blank=True)
    photo = models.ImageField(upload_to='clients/', blank=True, null=True)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text="Lower number appears first")

    class Meta:
        ordering = ['order', '-date']

    def __str__(self):
        return f"{self.name} — {self.rating}"
    
class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.email
    
class Prices_Section(models.Model):
    Title = models.CharField(max_length=120)
    Titleblue = models.CharField(max_length=120)
    pmaintext=models.TextField()

    price1=models.PositiveIntegerField()
    price2=models.PositiveIntegerField()
    price3=models.PositiveIntegerField()

    app_plan1=models.CharField(max_length=120)
    app_plan2=models.CharField(max_length=120)
    app_plan3=models.CharField(max_length=120)

    function1=models.CharField(max_length=120)
    function2=models.CharField(max_length=120)
    function3=models.CharField(max_length=120)
    function4=models.CharField(max_length=120)
    function5=models.CharField(max_length=120)

    storage_function1=models.CharField(max_length=120, default="20 TB of Storage")
    storage_function2=models.CharField(max_length=120, default="50 TB of Storage")
    storage_function3=models.CharField(max_length=120, default="120 TB of Storage")

    buttontext=models.CharField(max_length=120)

    Mainimg1=models.ImageField(upload_to='Img/', blank=True, null=True)
    Mainimg2=models.ImageField(upload_to='Img/', blank=True, null=True)
    Mainimg3=models.ImageField(upload_to='Img/', blank=True, null=True)

    lineimg=models.ImageField(upload_to='Img/', blank=True, null=True)

class Footer(models.Model):
    Title= models.CharField(max_length=200)
    Secondarytitle1=models.CharField(max_length=200)
    address=models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    Secondarytitle2=models.CharField(max_length=200)
    text1=models.CharField(max_length=200)
    text2=models.CharField(max_length=200)
    text3=models.CharField(max_length=200)
    text4=models.CharField(max_length=200)
    text5=models.CharField(max_length=200)

    Secondarytitle3=models.CharField(max_length=200)
    linktext1=models.CharField(max_length=200)
    linktext2=models.CharField(max_length=200)
    linktext3=models.CharField(max_length=200)
    linktext4=models.CharField(max_length=200)
    linktext5=models.CharField(max_length=200)
    linktext6=models.CharField(max_length=200)
    linktext7=models.CharField(max_length=200)
    linktext8=models.CharField(max_length=200)

    Secondarytitle4=models.CharField(max_length=200)
    ptext=models.TextField()
    Logo=models.ImageField(upload_to='logo/', blank=True, null=True)
