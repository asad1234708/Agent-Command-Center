from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
import asyncio

app = FastAPI(title="Agent Command Center")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TaskRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)


class TaskState:
    def __init__(self):
        self.status: Literal["idle", "running", "completed"] = "idle"
        self.prompt = ""
        self.messages = []
        self.current_step = ""
        self.result = ""


state = TaskState()


def now():
    return datetime.now().strftime("%H:%M:%S")


def add_message(agent: str, role: str, content: str, kind: str = "message"):
    state.messages.append(
        {
            "id": len(state.messages) + 1,
            "time": now(),
            "agent": agent,
            "role": role,
            "content": content,
            "kind": kind,
        }
    )


def build_task_result(prompt: str):
    normalized = prompt.lower()
    business_terms = (
        "business",
        "startup",
        "company",
        "revenue",
        "customer",
        "market",
        "sales",
        "marketing",
        "product",
        "profit",
        "plan",
    )

    if any(term in normalized for term in business_terms):
        return (
            f"Business request: {prompt}\n\n"
            "1. Business idea and goal\n"
            "• Clearly define the problem your business solves.\n"
            "• Define a single target customer and one primary goal.\n"
            "• Write a short value proposition: who you serve, what you offer, and why it is useful.\n\n"
            "2. Market and customer research\n"
            "• Identify 3 to 5 direct or indirect competitors.\n"
            "• Interview at least 10 potential customers.\n"
            "• Record customer needs, objections, preferred price, and buying channels.\n\n"
            "3. Product or service offer\n"
            "• Start with one small, focused offer instead of many products.\n"
            "• Create a minimum version that solves the highest-priority customer problem.\n"
            "• Define a basic package, delivery method, and expected result.\n\n"
            "4. 30-day execution plan\n"
            "• Week 1: validate the problem, audience, offer, and pricing.\n"
            "• Week 2: create a simple prototype or service process.\n"
            "• Week 3: launch to an initial group of customers.\n"
            "• Week 4: collect feedback and improve the offer.\n\n"
            "5. Pricing and revenue\n"
            "• Calculate the cost of delivery and a reasonable profit margin.\n"
            "• Start with a pilot price or small paid test.\n"
            "• Track monthly revenue, expenses, customer count, and conversion rate.\n\n"
            "6. Marketing and sales\n"
            "• Choose one primary channel, such as WhatsApp, Instagram, referrals, or local outreach.\n"
            "• Publish useful content that demonstrates the solution.\n"
            "• Use a clear call to action and follow up with interested customers.\n\n"
            "7. Success measures\n"
            "• Number of customer conversations\n"
            "• Number of paid customers\n"
            "• Revenue and gross profit\n"
            "• Repeat purchase or customer referral rate\n"
            "• Customer satisfaction and feedback\n\n"
            "8. Main risks and controls\n"
            "• Weak demand: validate before making large investments.\n"
            "• Low profit: review costs, pricing, and service efficiency.\n"
            "• Slow sales: test only one marketing channel at a time.\n"
            "• Business growth: document repeatable processes before scaling."
        )

    return (
        f"Task acknowledged: {prompt}\n\n"
        "1. Goal\n"
        "• State the required outcome in one clear sentence.\n"
        "• Separate the essential requirement from optional improvements.\n\n"
        "2. Inputs and constraints\n"
        "• Identify available resources, deadlines, tools, and restrictions.\n"
        "• Define measurable success criteria.\n\n"
        "3. Action plan\n"
        "• Prepare the smallest useful first version.\n"
        "• Perform focused implementation and validation.\n"
        "• Review the result against the original goal.\n\n"
        "4. Final verification\n"
        "• Check accuracy and completeness.\n"
        "• Document any remaining limitations or next steps."
    )


async def perform_task(prompt: str):
    state.status = "running"
    state.prompt = prompt
    state.messages = []
    state.result = ""

    add_message("Controller", "Planner", f"Received task: {prompt}", "command")
    await asyncio.sleep(0.6)

    state.current_step = "Splitting work between Agent Alpha and Agent Beta"
    add_message(
        "Controller",
        "Commander",
        "Break this task into an independent analysis and a practical execution plan.",
        "command",
    )
    await asyncio.sleep(0.7)

    add_message(
        "Agent Alpha",
        "Analyst",
        f"I analyzed the request and identified the required outcome: {prompt}",
        "receive",
    )
    await asyncio.sleep(0.8)

    normalized = prompt.lower()
    business_prompt = any(
        term in normalized
        for term in ("business", "startup", "company", "revenue", "customer", "market", "sales", "marketing", "product", "profit", "plan")
    )
    add_message(
        "Agent Alpha",
        "Analyst",
        (
            "Analysis: define the customer, problem, offer, market, budget, pricing, and measurable success criteria."
            if business_prompt
            else "Analysis: clarify the goal, identify inputs and constraints, and define measurable success criteria."
        ),
        "message",
    )
    await asyncio.sleep(0.7)

    add_message(
        "Agent Beta",
        "Executor",
        "I received Agent Alpha's analysis and am preparing an implementation checklist.",
        "receive",
    )
    await asyncio.sleep(0.8)

    add_message(
        "Agent Beta",
        "Executor",
        (
            "Execution plan: 1) validate demand, 2) build a minimum offer, 3) test pricing and sales, 4) measure results and improve."
            if business_prompt
            else "Execution plan: 1) understand the request, 2) implement changes, 3) run focused checks, 4) report verified results."
        ),
        "message",
    )
    await asyncio.sleep(0.7)

    add_message(
        "Agent Alpha",
        "Analyst",
        "Communication complete. Sending findings back to the Controller for final synthesis.",
        "transfer",
    )
    await asyncio.sleep(0.7)

    state.current_step = "Synthesizing final result"
    add_message(
        "Controller",
        "Commander",
        "Both agent reports received. Producing the final task output.",
        "command",
    )
    await asyncio.sleep(0.8)

    state.result = build_task_result(prompt)
    state.current_step = "Task completed"
    state.status = "completed"
    add_message("Controller", "Commander", "Task execution completed successfully.", "success")


@app.get("/api/status")
def get_status():
    return {
        "status": state.status,
        "prompt": state.prompt,
        "messages": state.messages,
        "currentStep": state.current_step,
        "result": state.result,
    }


@app.post("/api/tasks")
async def create_task(task: TaskRequest):
    if state.status == "running":
        return {"accepted": False, "reason": "A task is already running"}

    asyncio.create_task(perform_task(task.prompt.strip()))
    return {"accepted": True}


@app.post("/api/reset")
def reset_task():
    state.status = "idle"
    state.prompt = ""
    state.messages = []
    state.current_step = ""
    state.result = ""
    return {"accepted": True}
