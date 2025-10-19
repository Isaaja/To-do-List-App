# SimpleLMS - Todo App

Aplikasi Todo berbasis Django dengan fitur lengkap, berjalan di Docker dengan port 8001.

## 🚀 Quick Start

### Menjalankan dengan Docker

```bash
# Cara paling mudah - gunakan script:
docker_start.bat

# Atau manual:
docker-compose up --build -d
docker-compose exec django python manage.py migrate
docker-compose exec django python set_admin_password.py
```

### Akses Aplikasi

- **Todo App**: http://localhost:8001/todo/
- **Admin Panel**: http://localhost:8001/admin/

**Login:**

- Username: `admin`
- Password: `admin123`

## ✨ Fitur

- ✅ Create, Read, Update, Delete todos
- 🎯 Priority levels (Low, Medium, High) dengan color-coding
- 📊 Status tracking (Pending, In Progress, Completed)
- 🔍 Search dan filter functionality
- 📅 Due date management
- ✔️ Toggle completion status
- 👤 User-specific todos (setiap user punya todos sendiri)
- 🎨 Beautiful responsive UI dengan Bootstrap 5
- 📱 Mobile-friendly design

## 🗂️ Struktur Project

```
simplelms/
├── docker-compose.yml      # Docker configuration
├── Dockerfile              # Django container
├── requirements.txt        # Python dependencies
├── manage.py              # Django management
├── local_settings.py      # PostgreSQL config
│
├── docker_start.bat       # Start script
├── docker_stop.bat        # Stop script
├── docker_restart.bat     # Restart script
│
├── simplelms/            # Project settings
│   ├── settings.py       # Main settings
│   ├── urls.py          # URL routing
│   └── wsgi.py
│
├── todo/                 # Todo application
│   ├── models.py        # Todo model
│   ├── views.py         # Views (CRUD)
│   ├── forms.py         # Django forms
│   ├── urls.py          # App URLs
│   ├── admin.py         # Admin config
│   ├── migrations/      # Database migrations
│   └── templates/       # HTML templates
│       └── todo/
│           ├── base.html
│           ├── todo_list.html
│           ├── todo_detail.html
│           ├── todo_form.html
│           └── todo_confirm_delete.html
│
└── core/                # Core app (existing)
```

## 🐳 Docker Configuration

### Services

1. **django (simple_lms)**

   - Port: `8001` (host) → `8000` (container)
   - Auto-reload enabled
   - Volume: Project mounted to `/code`

2. **simple_db (PostgreSQL)**
   - Port: `5532` (host) → `5432` (container)
   - Database: `simple_lms`
   - User: `simple_user`
   - Password: `simple_password`

### Perintah Docker Berguna

```bash
# Start containers
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f

# Django commands
docker-compose exec django python manage.py [command]

# Access Django shell
docker-compose exec django python manage.py shell

# Create superuser
docker-compose exec django python manage.py createsuperuser
```

## 🔧 Development

### Membuat Perubahan Code

Code changes akan otomatis ter-reload (development mode).

### Membuat Perubahan Model

```bash
# Create migrations
docker-compose exec django python manage.py makemigrations

# Apply migrations
docker-compose exec django python manage.py migrate
```

### Mengubah Dependencies

Setelah update `requirements.txt`:

```bash
docker-compose up --build
```

## 📝 Todo Model

Model Todo mencakup:

- `title` - Judul todo (required)
- `description` - Deskripsi (optional)
- `priority` - Low, Medium, High
- `status` - Pending, In Progress, Completed
- `due_date` - Tanggal deadline (optional)
- `completed` - Boolean flag
- `user` - ForeignKey ke User (isolation per user)
- `created_at` - Timestamp otomatis
- `updated_at` - Timestamp otomatis

## 🎨 UI Features

- **Background**: Purple gradient (#667eea → #764ba2)
- **Framework**: Bootstrap 5
- **Icons**: Font Awesome 6.4.0
- **Design**: Responsive dan mobile-friendly
- **Color Coding**:
  - 🔴 High Priority (Red)
  - 🟡 Medium Priority (Yellow)
  - 🟢 Low Priority (Green)

## 🔐 Authentication

Semua views memerlukan authentication (`@login_required`).

Setiap user hanya bisa melihat dan mengelola todos mereka sendiri.

## 📚 Admin Panel

Django admin tersedia di `/admin/` dengan features:

- List display dengan filters
- Search functionality
- Inline editing
- Date hierarchy
- Bulk operations

## 🐛 Troubleshooting

### Container tidak start

```bash
# Cek logs
docker-compose logs

# Cek status
docker-compose ps
```

### Database connection error

Tunggu 10-15 detik setelah `docker-compose up` untuk PostgreSQL ready.

### Port sudah digunakan

Ubah port di `docker-compose.yml`:

```yaml
ports:
  - "8002:8000" # Ganti 8001 ke 8002
```

### Reset semua

```bash
docker-compose down -v
docker-compose up --build -d
docker-compose exec django python manage.py migrate
docker-compose exec django python set_admin_password.py
```

## 📄 Files Penting

- `CARA_PAKAI.txt` - Quick reference guide
- `.dockerignore` - Files excluded from Docker
- `.gitignore` - Files excluded from Git
- `set_admin_password.py` - Helper untuk set password admin

## 🎓 Technology Stack

- **Backend**: Django 5.2.7
- **Database**: PostgreSQL (Docker)
- **Frontend**: Bootstrap 5, Font Awesome 6
- **Container**: Docker & Docker Compose
- **Python**: 3.11+

## ✅ Checklist Setup

- [x] Docker Compose configured
- [x] Port 8001 configured
- [x] PostgreSQL configured
- [x] Todo app integrated
- [x] Templates created
- [x] Admin configured
- [x] Authentication enabled
- [x] Helper scripts created
- [x] Ready to run!

## 🎯 Next Steps

1. Pastikan Docker Desktop running
2. Jalankan `docker_start.bat`
3. Akses http://localhost:8001/todo/
4. Login dan mulai gunakan!

---

**Created**: October 19, 2025  
**Django Version**: 5.2.7  
**Python Version**: 3.11+  
**Port**: 8001  
**Status**: Ready! ✅
