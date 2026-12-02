
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

from services.grade_service import calculate_grade


# Fixed input snapshot used by all four jobs
STUDENT_DATA = {
    "id": 101,
    "name": "Ali Khan",
    "mark": 85
}


# Sequential and threading job functions
def save_student(data):
    time.sleep(2)
    return f"Student {data['name']} saved successfully"


def calculate_student_grade(data):
    time.sleep(2)
    grade = calculate_grade(data["mark"])
    return f"Grade calculated: {grade}"


def prepare_report(data):
    time.sleep(2)
    return f"Report prepared for {data['name']}"


def send_notification(data):
    time.sleep(2)
    return f"Notification sent to {data['name']}"


def run_sequential(data):
    """Run all four jobs one after another."""
    results = [
        save_student(data),
        calculate_student_grade(data),
        prepare_report(data),
        send_notification(data)
    ]
    return results


def run_threading(data):
    """Run all four jobs concurrently using threads."""
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [
            executor.submit(save_student, data),
            executor.submit(calculate_student_grade, data),
            executor.submit(prepare_report, data),
            executor.submit(send_notification, data)
        ]
        results = [future.result() for future in futures]

    return results


# Asynchronous versions of the four jobs
async def async_save_student(data):
    await asyncio.sleep(2)
    return f"Student {data['name']} saved successfully"


async def async_calculate_grade(data):
    await asyncio.sleep(2)
    grade = calculate_grade(data["mark"])
    return f"Grade calculated: {grade}"


async def async_prepare_report(data):
    await asyncio.sleep(2)
    return f"Report prepared for {data['name']}"


async def async_send_notification(data):
    await asyncio.sleep(2)
    return f"Notification sent to {data['name']}"


async def run_asyncio(data):
    """Run all four jobs concurrently using asyncio."""
    results = await asyncio.gather(
        async_save_student(data),
        async_calculate_grade(data),
        async_prepare_report(data),
        async_send_notification(data)
    )
    return results


def process_tasks(mode):
    """Run jobs using the selected processing mode and measure time."""
    # Use the same fixed input snapshot for every mode
    data = STUDENT_DATA.copy()

    start_time = time.perf_counter()

    if mode == "sequential":
        results = run_sequential(data)

    elif mode == "threading":
        results = run_threading(data)

    elif mode == "asyncio":
        results = asyncio.run(run_asyncio(data))

    else:
        raise ValueError("Invalid mode. Use sequential, threading, or asyncio")

    elapsed_time = time.perf_counter() - start_time

    return {
        "mode": mode,
        "elapsed_time": round(elapsed_time, 2),
        "results": results
    }
