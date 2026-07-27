from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from .models import CrowdReport, Route


class RouteRadaApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = get_user_model().objects.create_user(username='tester', password='secret123')
        self.route = Route.objects.create(name='Route 1', origin='Town', destination='Market')

    def test_create_route_and_report(self):
        self.client.force_authenticate(user=self.user)
        route_response = self.client.post('/api/routes/', {'name': 'Route 2', 'origin': 'Home', 'destination': 'School'}, format='json')
        self.assertEqual(route_response.status_code, status.HTTP_201_CREATED)

        report_response = self.client.post('/api/reports/', {
            'route': route_response.json()['id'],
            'crowd_level': 'medium',
            'comment': 'A bit busy',
        }, format='json')
        self.assertEqual(report_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CrowdReport.objects.count(), 1)

    def test_list_reports_returns_latest_first(self):
        CrowdReport.objects.create(route=self.route, user=self.user, crowd_level='empty', comment='First')
        CrowdReport.objects.create(route=self.route, user=self.user, crowd_level='full', comment='Second')

        response = self.client.get('/api/reports/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()[0]['comment'], 'Second')

    def test_filter_reports_by_route_and_location(self):
        other_route = Route.objects.create(name='Route 3', origin='West', destination='Town', location='West Gate')
        CrowdReport.objects.create(route=self.route, user=self.user, crowd_level='light', comment='Busy')
        CrowdReport.objects.create(route=other_route, user=self.user, crowd_level='full', comment='Packed')

        route_filter = self.client.get(f'/api/reports/?route={other_route.id}')
        self.assertEqual(route_filter.status_code, status.HTTP_200_OK)
        self.assertEqual(len(route_filter.json()), 1)
        self.assertEqual(route_filter.json()[0]['comment'], 'Packed')

        location_filter = self.client.get('/api/reports/?location=west')
        self.assertEqual(location_filter.status_code, status.HTTP_200_OK)
        self.assertEqual(len(location_filter.json()), 1)
