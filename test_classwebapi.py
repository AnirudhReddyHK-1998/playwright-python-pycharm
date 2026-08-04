from typing import Any

import playwright
from playwright.sync_api import Playwright


class webapi:

    def gettoken(self, playwright : Playwright):
        apirequest=playwright.request.new_context(base_url="https://rahulshettyacademy.com", ignore_https_errors=True)
        response=apirequest.post("/api/ecom/auth/login",
                                 data={"userEmail": "anirudhrrr@gmail.com", "userPassword": "Anirudh@123"})
        assert response.ok
        response_body=response.json()
        print(response_body)
        return response_body["token"]



    def order(self, playwright: Playwright):
        token=self.gettoken(playwright)
        apirequestorder = playwright.request.new_context(base_url="https://rahulshettyacademy.com", ignore_https_errors=True)
        response=apirequestorder.post("/api/ecom/order/create-order",
                            data={"orders": [{"country": "India", "productOrderedId": "6960eac0c941646b7a8b3e68"}]} ,
                             headers={"Authorization": token,
                                      "Content-Type": "application/json"})
        response_body=response.json()
        print(response_body)
        return  response_body["orders"][0]





