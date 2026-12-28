from functools import wraps


class RequestLogger:

    def __call__(self, func):

        @wraps(func)
        def wrapper(client, endpoint, *args, **kwargs):

            method = func.__name__.replace("_request", "").upper()
            body = kwargs.get("body") or kwargs.get("params")
            what_i_am_doing = kwargs.get("what_i_am_doing")

            client.log_request(
                method, endpoint, body, what_i_am_doing
            )

            response = func(client, endpoint, *args, **kwargs)

            client.log_response(response, what_i_am_doing)

            return response

        return wrapper