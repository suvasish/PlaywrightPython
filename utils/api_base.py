from playwright.sync_api import Playwright


class APIUtils:

    order_payload = {
        "orders":
            [
                {
                    "country": "Australia",
                    "productOrderedId": "6960ea76c941646b7a8b3dd5"
                }
            ]
    }

    def get_token(self, palywright: Playwright, email, password):
        api_request_context = palywright.request.new_context(
            base_url="https://rahulshettyacademy.com"
        )

        response = api_request_context.post(
            "/api/ecom/auth/login",
            headers={"Content-Type": "application/json"},
            data={"userEmail": email, "userPassword": password},
        )
        if response.ok:
            response_body = response.json()
            return response_body["token"]
        raise Exception(response.json())

    def create_order(self, playwright: Playwright, email, password):
        token = self.get_token(playwright, email, password)
        print(f"TOKEN {token}")

        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": token

            },
            data=self.order_payload
        )

        if response.ok:
            response_body = response.json()
            return response_body
        raise Exception(response.json())
