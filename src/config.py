# src/config.py

BASE_URL = "https://qa-scooter.praktikum-services.ru"

class Api_Urls:
    CREATE_COURIER           = "api/v1/courier"
    LOGIN_COURIER            = "api/v1/courier/login"
    DELETE_COURIER           = "api/v1/courier/{courier_id}"
    GET_COURIER_ORDERS_COUNT = "api/v1/courier/orders"

    FINISH_ORDER             = "api/v1/orders/finish/{order_id}"
    CANCEL_ORDER             = "api/v1/orders/cancel"
    GET_ORDERS               = "api/v1/orders"
    GET_ORDER                = "api/v1/orders/track"
    ACCEPT_ORDER             = "api/v1/orders/accept/{order_id}"
    CREATE_ORDER             = "api/v1/orders"

    PING_SERVER              = "api/v1/ping"
    SEARCH_METRO_STATION     = "api/v1/stations/search"