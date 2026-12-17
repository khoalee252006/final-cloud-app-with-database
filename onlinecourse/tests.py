from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Choice, Course, Enrollment, Question, Submission


class ExamFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('learner', password='pass12345', first_name='Ann')
        self.course = Course.objects.create(name='Django', description='d')
        self.enrollment = Enrollment.objects.create(user=self.user, course=self.course)
        self.q1 = Question.objects.create(course=self.course, content='Q1', grade=50)
        self.q1_ok = Choice.objects.create(question=self.q1, content='a', is_correct=True)
        self.q1_bad = Choice.objects.create(question=self.q1, content='b', is_correct=False)
        self.q2 = Question.objects.create(course=self.course, content='Q2', grade=50)
        self.q2_ok1 = Choice.objects.create(question=self.q2, content='c', is_correct=True)
        self.q2_ok2 = Choice.objects.create(question=self.q2, content='d', is_correct=True)
        self.client.login(username='learner', password='pass12345')

    def _submit(self, choices):
        data = {f'choice_{c.id}': c.id for c in choices}
        return self.client.post(reverse('onlinecourse:submit', args=(self.course.id,)), data)

    def test_is_get_score(self):
        self.assertTrue(self.q2.is_get_score([self.q2_ok1.id, self.q2_ok2.id]))
        self.assertFalse(self.q2.is_get_score([self.q2_ok1.id]))
        self.assertFalse(self.q1.is_get_score([self.q1_ok.id, self.q1_bad.id]))

    def test_full_marks_shows_congratulations(self):
        resp = self._submit([self.q1_ok, self.q2_ok1, self.q2_ok2])
        sub = Submission.objects.get()
        self.assertRedirects(resp, reverse('onlinecourse:exam_result', args=(self.course.id, sub.id)))
        page = self.client.get(resp.url)
        self.assertEqual(page.context['grade'], 100)
        self.assertContains(page, 'Congratulations')

    def test_partial_marks_fails(self):
        resp = self._submit([self.q1_ok, self.q2_ok1])
        page = self.client.get(resp.url)
        self.assertEqual(page.context['grade'], 50)
        self.assertContains(page, 'Failed')

    def test_course_details_lists_lessons_and_exam(self):
        self.course.lesson_set.create(title='Intro', order=0, content='x')
        page = self.client.get(reverse('onlinecourse:course_details', args=(self.course.id,)))
        self.assertContains(page, 'Intro')
        self.assertContains(page, f'name="choice_{self.q1_ok.id}"')
