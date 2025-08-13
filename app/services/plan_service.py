from app.models.plan import Plan
from app import db

class PlanService:
    @staticmethod
    def create_plan(name, description):
        new_plan = Plan(name=name, description=description)
        db.session.add(new_plan)
        db.session.commit()
        return new_plan

    @staticmethod
    def get_plan(plan_id):
        return Plan.query.get(plan_id)

    @staticmethod
    def update_plan(plan_id, name, description):
        plan = Plan.query.get(plan_id)
        if plan:
            plan.name = name
            plan.description = description
            db.session.commit()
        return plan

    @staticmethod
    def delete_plan(plan_id):
        plan = Plan.query.get(plan_id)
        if plan:
            db.session.delete(plan)
            db.session.commit()
        return plan
