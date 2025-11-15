#!/usr/bin/env python
"""
Seed script to populate the database with sample data for testing
Run with: python seed_data.py
"""

import os
import django
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portal.models import User, Course, Schedule, Exam, Fee, Grade, Registration, Announcement

def clear_data():
    """Clear all existing data"""
    print("🗑️  Clearing existing data...")
    Announcement.objects.all().delete()
    Registration.objects.all().delete()
    Grade.objects.all().delete()
    Fee.objects.all().delete()
    Exam.objects.all().delete()
    Schedule.objects.all().delete()
    Course.objects.all().delete()
    User.objects.all().delete()
    print("✅ Data cleared!")

def create_users():
    """Create sample users"""
    print("\n👥 Creating users...")
    
    users = [
        User.objects.create_user(
            student_id='32315334005',
            password='test123',
            name='موسى',
            email='mousa@student.bau.edu.jo',
            faculty='كلية الهندسة التكنولوجية',
            semester='الفصل الأول 2024/2025',
            cumulative_gpa=3.45,
            credit_hours=90,
            academic_status='منتظم',
            phone='0791234567',
            national_id='9876543210',
            nationality='أردني',
            birth_place='السلط'
        ),
        User.objects.create_user(
            student_id='2021001',
            password='test123',
            name='أحمد محمد العلي',
            email='ahmed@student.bau.edu.jo',
            faculty='كلية تكنولوجيا المعلومات',
            semester='الفصل الأول 2024/2025',
            cumulative_gpa=3.45,
            credit_hours=90,
            academic_status='منتظم'
        ),
        User.objects.create_user(
            student_id='2021002',
            password='test123',
            name='فاطمة أحمد السعدي',
            email='fatima@student.bau.edu.jo',
            faculty='كلية الهندسة',
            semester='الفصل الأول 2024/2025',
            cumulative_gpa=3.78,
            credit_hours=95,
            academic_status='منتظم'
        ),
        User.objects.create_user(
            student_id='2022001',
            password='test123',
            name='محمد خالد الأحمد',
            email='mohammad@student.bau.edu.jo',
            faculty='كلية إدارة الأعمال',
            semester='الفصل الأول 2024/2025',
            cumulative_gpa=3.12,
            credit_hours=60,
            academic_status='منتظم'
        ),
    ]
    
    print(f"✅ Created {len(users)} users")
    return users

def create_courses():
    """Create sample courses"""
    print("\n📚 Creating courses...")
    
    courses = [
        Course.objects.create(
            course_code='CS101',
            course_name='مقدمة في البرمجة',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='CS201',
            course_name='هياكل البيانات والخوارزميات',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='CS301',
            course_name='قواعد البيانات',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='CS302',
            course_name='تطوير تطبيقات الويب',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='MATH101',
            course_name='حساب التفاضل والتكامل',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='ENG101',
            course_name='اللغة الإنجليزية (1)',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='CS401',
            course_name='الذكاء الاصطناعي',
            credit_hours=3
        ),
        Course.objects.create(
            course_code='CS402',
            course_name='أمن المعلومات',
            credit_hours=3
        ),
    ]
    
    print(f"✅ Created {len(courses)} courses")
    return courses

def create_schedules(courses):
    """Create sample schedules"""
    print("\n📅 Creating schedules...")
    
    schedules = [
        Schedule.objects.create(
            course=courses[0],  # CS101
            day='sunday',
            start_time='08:00',
            end_time='10:00',
            room='A101',
            instructor='د. محمد أحمد الخطيب'
        ),
        Schedule.objects.create(
            course=courses[1],  # CS201
            day='sunday',
            start_time='10:00',
            end_time='12:00',
            room='A102',
            instructor='د. سارة علي المصري'
        ),
        Schedule.objects.create(
            course=courses[2],  # CS301
            day='monday',
            start_time='08:00',
            end_time='10:00',
            room='B201',
            instructor='د. خالد محمود السعدي'
        ),
        Schedule.objects.create(
            course=courses[3],  # CS302
            day='monday',
            start_time='12:00',
            end_time='14:00',
            room='B202',
            instructor='د. نور الدين حسن'
        ),
        Schedule.objects.create(
            course=courses[4],  # MATH101
            day='tuesday',
            start_time='08:00',
            end_time='10:00',
            room='C101',
            instructor='د. أحمد فاروق'
        ),
        Schedule.objects.create(
            course=courses[5],  # ENG101
            day='wednesday',
            start_time='10:00',
            end_time='12:00',
            room='D101',
            instructor='Ms. Sarah Johnson'
        ),
        Schedule.objects.create(
            course=courses[0],  # CS101 - Lab
            day='thursday',
            start_time='14:00',
            end_time='16:00',
            room='Lab A',
            instructor='م. عمر الزعبي'
        ),
    ]
    
    print(f"✅ Created {len(schedules)} schedule entries")
    return schedules

def create_exams(courses):
    """Create sample exams"""
    print("\n📝 Creating exams...")
    
    today = datetime.now().date()
    
    exams = [
        # Midterm exams
        Exam.objects.create(
            course=courses[0],
            exam_type='midterm',
            exam_date=today + timedelta(days=15),
            exam_time='10:00',
            hall='1711'
        ),
        Exam.objects.create(
            course=courses[1],
            exam_type='midterm',
            exam_date=today + timedelta(days=17),
            exam_time='10:00',
            hall='1733'
        ),
        Exam.objects.create(
            course=courses[2],
            exam_type='midterm',
            exam_date=today + timedelta(days=20),
            exam_time='12:00',
            hall='1711'
        ),
        
        # Final exams
        Exam.objects.create(
            course=courses[0],
            exam_type='final',
            exam_date=today + timedelta(days=60),
            exam_time='10:00',
            hall='1711'
        ),
        Exam.objects.create(
            course=courses[1],
            exam_type='final',
            exam_date=today + timedelta(days=62),
            exam_time='10:00',
            hall='1733'
        ),
        Exam.objects.create(
            course=courses[2],
            exam_type='final',
            exam_date=today + timedelta(days=65),
            exam_time='12:00',
            hall='1722'
        ),
        Exam.objects.create(
            course=courses[3],
            exam_type='final',
            exam_date=today + timedelta(days=67),
            exam_time='10:00',
            hall='1711'
        ),
    ]
    
    print(f"✅ Created {len(exams)} exams")
    return exams

def create_fees(users):
    """Create sample fees"""
    print("\n💰 Creating fees...")
    
    today = datetime.now().date()
    
    fees = [
        # User 1 fees (Mousa - 32315334005)
        Fee.objects.create(
            student=users[0],
            description='رسوم الساعات',
            amount=600.00,
            status='paid',
            due_date=today - timedelta(days=20),
            paid_date=today - timedelta(days=15)
        ),
        Fee.objects.create(
            student=users[0],
            description='رسوم التسجيل',
            amount=55.00,
            status='paid',
            due_date=today - timedelta(days=20),
            paid_date=today - timedelta(days=15)
        ),
        
        # User 2 fees (Ahmed)
        Fee.objects.create(
            student=users[0],
            description='رسوم الساعات',
            amount=600.00,
            status='paid',
            due_date=today - timedelta(days=20),
            paid_date=today - timedelta(days=15)
        ),
        Fee.objects.create(
            student=users[0],
            description='رسوم التسجيل',
            amount=55.00,
            status='paid',
            due_date=today - timedelta(days=20),
            paid_date=today - timedelta(days=15)
        ),
    ]
    
    print(f"✅ Created {len(fees)} fee entries")
    return fees

def create_grades(users, courses):
    """Create sample grades"""
    print("\n📊 Creating grades...")
    
    grades = [
        # User 1 grades
        Grade.objects.create(
            student=users[0],
            course=courses[0],
            semester='الفصل الأول 2023/2024',
            grade='A',
            grade_points=4.0
        ),
        Grade.objects.create(
            student=users[0],
            course=courses[1],
            semester='الفصل الثاني 2023/2024',
            grade='B+',
            grade_points=3.5
        ),
        Grade.objects.create(
            student=users[0],
            course=courses[4],
            semester='الفصل الأول 2023/2024',
            grade='B',
            grade_points=3.25
        ),
        Grade.objects.create(
            student=users[0],
            course=courses[5],
            semester='الفصل الأول 2023/2024',
            grade='A-',
            grade_points=3.75
        ),
        
        # User 2 grades
        Grade.objects.create(
            student=users[1],
            course=courses[0],
            semester='الفصل الأول 2023/2024',
            grade='A',
            grade_points=4.0
        ),
        Grade.objects.create(
            student=users[1],
            course=courses[1],
            semester='الفصل الثاني 2023/2024',
            grade='A',
            grade_points=4.0
        ),
    ]
    
    print(f"✅ Created {len(grades)} grade entries")
    return grades

def create_registrations(users, courses):
    """Create sample registrations"""
    print("\n📝 Creating registrations...")
    
    today = datetime.now().date()
    
    registrations = [
        # User 1 registrations
        Registration.objects.create(
            student=users[0],
            course=courses[2],  # CS301
            semester='الفصل الأول 2024/2025',
            registration_date=today - timedelta(days=30)
        ),
        Registration.objects.create(
            student=users[0],
            course=courses[3],  # CS302
            semester='الفصل الأول 2024/2025',
            registration_date=today - timedelta(days=30)
        ),
        Registration.objects.create(
            student=users[0],
            course=courses[6],  # CS401
            semester='الفصل الأول 2024/2025',
            registration_date=today - timedelta(days=30)
        ),
        
        # User 2 registrations
        Registration.objects.create(
            student=users[1],
            course=courses[2],  # CS301
            semester='الفصل الأول 2024/2025',
            registration_date=today - timedelta(days=28)
        ),
        Registration.objects.create(
            student=users[1],
            course=courses[7],  # CS402
            semester='الفصل الأول 2024/2025',
            registration_date=today - timedelta(days=28)
        ),
    ]
    
    print(f"✅ Created {len(registrations)} registration entries")
    return registrations

def create_announcements():
    """Create sample announcements"""
    print("\n📢 Creating announcements...")
    
    announcements = [
        Announcement.objects.create(
            title='تذكير: موعد الامتحانات النصفية',
            content='تبدأ الامتحانات النصفية يوم الأحد الموافق 15 من الشهر الجاري. يرجى من الطلبة مراجعة الجداول والاستعداد الجيد.',
            priority='high'
        ),
        Announcement.objects.create(
            title='إجازة رسمية',
            content='تعلن الجامعة عن إجازة رسمية يوم الخميس القادم بمناسبة عيد الاستقلال. الدوام سيستأنف يوم الأحد.',
            priority='medium'
        ),
        Announcement.objects.create(
            title='ورشة عمل: تطوير تطبيقات الويب',
            content='تدعوكم كلية تكنولوجيا المعلومات لحضور ورشة عمل حول تطوير تطبيقات الويب باستخدام Django و React. التسجيل مفتوح حتى نهاية الأسبوع.',
            priority='low'
        ),
        Announcement.objects.create(
            title='تحديث: نظام التسجيل الإلكتروني',
            content='تم تحديث نظام التسجيل الإلكتروني. يمكنكم الآن التسجيل للمواد الاختيارية من خلال البوابة الإلكترونية.',
            priority='medium'
        ),
        Announcement.objects.create(
            title='موعد آخر لدفع الرسوم',
            content='آخر موعد لدفع رسوم الفصل الدراسي هو 30 من الشهر الجاري. يرجى الالتزام بالموعد لتجنب الغرامات.',
            priority='high'
        ),
        Announcement.objects.create(
            title='محاضرة: الذكاء الاصطناعي والمستقبل',
            content='محاضرة عامة بعنوان "الذكاء الاصطناعي ومستقبل التكنولوجيا" يوم الأربعاء الساعة 2 ظهراً في القاعة الرئيسية.',
            priority='low'
        ),
    ]
    
    print(f"✅ Created {len(announcements)} announcements")
    return announcements

def main():
    """Main seeding function"""
    print("=" * 60)
    print("🌱 Starting database seeding...")
    print("=" * 60)
    
    # Clear existing data
    clear_data()
    
    # Create data
    users = create_users()
    courses = create_courses()
    schedules = create_schedules(courses)
    exams = create_exams(courses)
    fees = create_fees(users)
    grades = create_grades(users, courses)
    registrations = create_registrations(users, courses)
    announcements = create_announcements()
    
    print("\n" + "=" * 60)
    print("✅ Database seeding completed successfully!")
    print("=" * 60)
    print("\n📋 Summary:")
    print(f"   - Users: {len(users)}")
    print(f"   - Courses: {len(courses)}")
    print(f"   - Schedules: {len(schedules)}")
    print(f"   - Exams: {len(exams)}")
    print(f"   - Fees: {len(fees)}")
    print(f"   - Grades: {len(grades)}")
    print(f"   - Registrations: {len(registrations)}")
    print(f"   - Announcements: {len(announcements)}")
    print("\n🔐 Test Login Credentials:")
    print("   Primary Student - Mousa:")
    print("     Student ID: 32315334005")
    print("     Password: test123")
    print("   ")
    print("   Alternative Students:")
    print("     Student ID: 2021001 (Ahmed) - Password: test123")
    print("     Student ID: 2021002 (Fatima) - Password: test123")
    print("     Student ID: 2022001 (Mohammad) - Password: test123")
    print("=" * 60)

if __name__ == '__main__':
    main()
