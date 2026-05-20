from django.test import TestCase
from django.urls import reverse
from snippets.models import Snippet, User
from snippets.serializers import *


class SnippetTestCase(TestCase):

    def setUp(self):
        user = User.objects.create(username='zachary', password='password123')

    def test_code_can_create(self):
        example = Snippet.objects.create(code='abc', owner=User.objects.get(username='zachary'))
        found = Snippet.objects.all().get(pk=example.id)
        self.assertEqual(found.code, 'abc')



class CodeHighlightingViewTests(TestCase):

    def create_highlight_url(self, url):
        return url + 'highlight/'

    def setUp(self):
        user = User.objects.create(username='zachary', password='password123')
        example = Snippet.objects.create(code='abc', owner=User.objects.get(username='zachary'))

    def test_existing_code_highlighting(self):
        temp_obj = Snippet.objects.get(code='abc')
        url = self.create_highlight_url(reverse('snippet-detail', kwargs={'pk':temp_obj.id}))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "DOCTYPE")

    def test_sanity(self):
        self.assertEqual(1, 1)
