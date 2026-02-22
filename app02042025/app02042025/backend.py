# import reflex as rx

# from google.auth.transport import requests
# from google.oauth2.id_token import verify_oauth2_token

# CLIENT_ID = "693590937786-km95k6s0bq0lgd7n6nclhkpn2cgk88sa.apps.googleusercontent.com"



# # class State(rx.State):
# #     """The app state."""

# #     ...
# #     def on_success(self, id_token: dict):
# #         print(
# #             verify_oauth2_token(
# #                 id_token["credential"],
# #                 requests.Request(),
# #                 CLIENT_ID,
# #             )
# #         )


# import json
# from typing import Any


# class State(rx.State):
#     id_token_json: str = rx.LocalStorage()

#     def on_success(self, id_token: dict):
#         print(
#             verify_oauth2_token(
#                 id_token["credential"],
#                 requests.Request(),
#                 CLIENT_ID,
#             )
#         )
#         self.id_token_json = json.dumps(id_token)

#     @rx.var(cache=True)
#     def tokeninfo(self) -> dict[str, Any]:
#         try:
#             return verify_oauth2_token(
#                 json.loads(self.id_token_json)[
#                     "credential"
#                 ],
#                 requests.Request(),
#                 CLIENT_ID,
#             )
#         except Exception as exc:
#             if self.id_token_json:
#                 print(f"Error verifying token: {exc}")
#         return {}

#     def logout(self):
#         self.id_token_json = ""


#     @rx.var
#     def token_is_valid(self) -> bool:
#         try:
#             return bool(
#                 self.tokeninfo
#                 and int(self.tokeninfo.get("exp", 0))
#                 > time.time()
#             )
#         except Exception:
#             return False

#     @rx.var(cache=True)
#     def protected_content(self) -> str:
#         if self.token_is_valid:
#             return f"This content can only be viewed by a logged in User. Nice to see you {self.tokeninfo['name']}"
#         return "Not logged in."