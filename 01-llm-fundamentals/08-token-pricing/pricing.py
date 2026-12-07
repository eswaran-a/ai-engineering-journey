def calculate_token_cost(token_count, price_per_million):
    cost = (token_count / 1_000_000) * price_per_million
    return cost


def calculate_request_cost(
    input_tokens,
    output_tokens,
    input_price,
    output_price
):
    input_cost = calculate_token_cost(
        input_tokens, input_price
    )

    output_cost = calculate_token_cost(
        output_tokens, output_price
    )

    total_cost = input_cost + output_cost

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }

def calculate_usage_cost(request_cost, requests_per_day):
    daily_cost = request_cost * requests_per_day
    monthly_cost = daily_cost * 30

    return {
        "daily_cost": daily_cost,
        "monthly_cost": monthly_cost
    }

def calculate_cached_request_cost(
    cached_input_tokens,
    normal_input_tokens,
    output_tokens,
    input_price,
    cached_input_price,
    output_price
):
    cached_cost = calculate_token_cost(
        cached_input_tokens,
        cached_input_price
    )

    normal_cost = calculate_token_cost(
        normal_input_tokens,
        input_price
    )

    output_cost = calculate_token_cost(
        output_tokens,
        output_price
    )

    total_cost = cached_cost + normal_cost + output_cost

    return {
        "cached_input_cost": cached_cost,
        "normal_input_cost": normal_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }

def calculate_cost_per_1000_requests(request_cost):
    return request_cost * 1000


def calculate_monthly_cost(request_cost, requests_per_day):
    daily_cost = request_cost * requests_per_day
    monthly_cost = daily_cost * 30

    return {
        "daily_cost": daily_cost,
        "monthly_cost": monthly_cost
    }