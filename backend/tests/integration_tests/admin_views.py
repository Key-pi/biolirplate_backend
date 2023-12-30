from django.contrib import admin
from django.test import TransactionTestCase
from django.urls import reverse_lazy

from tests.test_utils.settings_modificators import test_settings


@test_settings
class AdminViewsTest(TransactionTestCase):

    async def test_docs_page(self):
        response = await self.async_client.get(path=reverse_lazy('swagger-ui'))
        self.assertEquals(200, response.status_code)

    async def test_api_schema(self):
        response = await self.async_client.get(path=reverse_lazy('schema'))
        self.assertEquals(200, response.status_code)


class AbstractTestAdminPage:
    model_admin: admin.ModelAdmin

    # @property
    # def model(self):
    #     self.model_admin.Meta._model
