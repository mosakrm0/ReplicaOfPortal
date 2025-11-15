from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class UserManager(BaseUserManager):
    """Custom user manager"""
    
    def create_user(self, student_id, password=None, **extra_fields):
        if not student_id:
            raise ValueError('Student ID is required')
        user = self.model(student_id=student_id, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, student_id, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(student_id, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """Custom user model for students"""
    
    student_id = models.CharField(max_length=50, unique=True, verbose_name='رقم الطالب')
    name = models.CharField(max_length=200, verbose_name='الاسم')
    email = models.EmailField(blank=True, null=True, verbose_name='البريد الإلكتروني')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='رقم الهاتف')
    national_id = models.CharField(max_length=20, blank=True, null=True, verbose_name='الرقم الوطني')
    nationality = models.CharField(max_length=50, default='أردنية', verbose_name='الجنسية')
    birth_place = models.CharField(max_length=100, blank=True, null=True, verbose_name='مكان الولادة')
    faculty = models.CharField(max_length=200, verbose_name='الكلية')
    academic_status = models.CharField(max_length=50, default='نشط', verbose_name='الحالة الأكاديمية')
    semester = models.CharField(max_length=50, verbose_name='الفصل الدراسي')
    cumulative_gpa = models.DecimalField(max_digits=4, decimal_places=2, default=0, verbose_name='المعدل التراكمي')
    credit_hours = models.IntegerField(default=0, verbose_name='الساعات المعتمدة')
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'student_id'
    REQUIRED_FIELDS = ['name', 'faculty']
    
    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'
    
    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Course(models.Model):
    """Course model"""
    
    course_code = models.CharField(max_length=20, unique=True, verbose_name='رمز المادة')
    course_name = models.CharField(max_length=200, verbose_name='اسم المادة')
    credit_hours = models.IntegerField(verbose_name='الساعات المعتمدة')
    description = models.TextField(blank=True, null=True, verbose_name='الوصف')
    prerequisites = models.ManyToManyField('self', blank=True, symmetrical=False, verbose_name='المتطلبات السابقة')
    
    class Meta:
        verbose_name = 'مادة'
        verbose_name_plural = 'المواد'
    
    def __str__(self):
        return f"{self.course_code} - {self.course_name}"


class Schedule(models.Model):
    """Class schedule model"""
    
    DAYS_CHOICES = [
        ('sunday', 'الأحد'),
        ('monday', 'الاثنين'),
        ('tuesday', 'الثلاثاء'),
        ('wednesday', 'الأربعاء'),
        ('thursday', 'الخميس'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='schedules', verbose_name='المادة')
    day = models.CharField(max_length=20, choices=DAYS_CHOICES, verbose_name='اليوم')
    start_time = models.TimeField(verbose_name='وقت البدء')
    end_time = models.TimeField(verbose_name='وقت الانتهاء')
    room = models.CharField(max_length=50, verbose_name='القاعة')
    instructor = models.CharField(max_length=200, verbose_name='المدرس')
    
    class Meta:
        verbose_name = 'جدول'
        verbose_name_plural = 'الجداول'
    
    def __str__(self):
        return f"{self.course.course_code} - {self.get_day_display()} {self.start_time}"


class Registration(models.Model):
    """Student course registration"""
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='registrations', verbose_name='الطالب')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='المادة')
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, null=True, blank=True, verbose_name='الجدول')
    semester = models.CharField(max_length=50, verbose_name='الفصل الدراسي')
    registration_date = models.DateTimeField(default=timezone.now, verbose_name='تاريخ التسجيل')
    
    class Meta:
        verbose_name = 'تسجيل'
        verbose_name_plural = 'التسجيلات'
        unique_together = ['student', 'course', 'semester']
    
    def __str__(self):
        return f"{self.student.name} - {self.course.course_code}"


class Grade(models.Model):
    """Student grades"""
    
    GRADE_CHOICES = [
        ('A', 'A'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B', 'B'),
        ('B-', 'B-'),
        ('C+', 'C+'),
        ('C', 'C'),
        ('C-', 'C-'),
        ('D+', 'D+'),
        ('D', 'D'),
        ('D-', 'D-'),
        ('F', 'F'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='grades', verbose_name='الطالب')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='المادة')
    semester = models.CharField(max_length=50, verbose_name='الفصل الدراسي')
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, verbose_name='الدرجة')
    grade_points = models.DecimalField(max_digits=3, decimal_places=2, verbose_name='النقاط')
    
    class Meta:
        verbose_name = 'درجة'
        verbose_name_plural = 'الدرجات'
        unique_together = ['student', 'course', 'semester']
    
    def __str__(self):
        return f"{self.student.name} - {self.course.course_code}: {self.grade}"


class Fee(models.Model):
    """Student fees"""
    
    STATUS_CHOICES = [
        ('pending', 'معلق'),
        ('paid', 'مدفوع'),
        ('overdue', 'متأخر'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='fees', verbose_name='الطالب')
    description = models.CharField(max_length=200, verbose_name='الوصف')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='المبلغ')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='الحالة')
    due_date = models.DateField(verbose_name='تاريخ الاستحقاق')
    paid_date = models.DateField(blank=True, null=True, verbose_name='تاريخ الدفع')
    
    class Meta:
        verbose_name = 'رسم'
        verbose_name_plural = 'الرسوم'
    
    def __str__(self):
        return f"{self.student.name} - {self.description}: {self.amount}"


class Exam(models.Model):
    """Exam schedule"""
    
    EXAM_TYPE_CHOICES = [
        ('midterm', 'نصفي'),
        ('final', 'نهائي'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams', verbose_name='المادة')
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPE_CHOICES, verbose_name='نوع الامتحان')
    exam_date = models.DateField(verbose_name='تاريخ الامتحان')
    exam_time = models.TimeField(verbose_name='وقت الامتحان')
    hall = models.CharField(max_length=50, blank=True, null=True, verbose_name='القاعة')
    notes = models.TextField(blank=True, null=True, verbose_name='ملاحظات')
    
    class Meta:
        verbose_name = 'امتحان'
        verbose_name_plural = 'الامتحانات'
    
    def __str__(self):
        return f"{self.course.course_code} - {self.get_exam_type_display()}"


class Announcement(models.Model):
    """Announcements"""
    
    PRIORITY_CHOICES = [
        ('low', 'عادي'),
        ('medium', 'متوسط'),
        ('high', 'عاجل'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='العنوان')
    content = models.TextField(verbose_name='المحتوى')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='low', verbose_name='الأولوية')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='تاريخ الإنشاء')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاريخ التحديث')
    
    class Meta:
        verbose_name = 'إعلان'
        verbose_name_plural = 'الإعلانات'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
