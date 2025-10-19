from django.test import TestCase
from django.contrib.auth.models import User
from .models import Todo


class TodoModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.todo = Todo.objects.create(
            title='Test Todo',
            description='Test Description',
            user=self.user,
            priority='high',
            status='pending'
        )
    
    def test_todo_creation(self):
        """Test that a todo can be created"""
        self.assertEqual(self.todo.title, 'Test Todo')
        self.assertEqual(self.todo.user, self.user)
        self.assertFalse(self.todo.completed)
    
    def test_todo_str(self):
        """Test the string representation of a todo"""
        self.assertEqual(str(self.todo), 'Test Todo')

