manage.py = uesd to run any django command
            ex: python manage.py runserver 

settings.py = uesd to config the project settings
              config path, folder,db

urls.py = uesd to store paths, routes, pages in the django  project



--28,04,2026--

QA = Quality Assurance
Django App ជាផ្នែកតូចៗ​.(Small Container, Module) នៅក្នុង​ Project ទាំងមូលដែលបញ្ចាក់ពី Feature ដាច់ដោយឡែកណាមួយ។
Examples:
1. App User
2. App Inventory
3. App Settings
4. App Sale

--07,05.2026-- ORM = Object Relational Mapping
-acedemic app-
ក្រោយពីបង្កើត​ Model ណាមួយនៅក្នុង​ file midels.py យើងត្រូវ​ run commands 
1. python manage.py makemiggrations : ប្រើដើម្បីបង្កើត​ migration file ឬ​ script code files ទុកសម្រាប់​
    apply ​ការផ្លាស់ប្តូររបស់​ Database
2. python manage.py migrate : ប្រើដើម្បី​ apply រាល់​ migrations ឬ​  
apply រាល់ការផ្លាស់ប្តូរចូលក្នុង​ Database

