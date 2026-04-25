from aws_cdk import (
    aws_ssm as ssm,
    Stack,
)
from constructs import Construct

class InfraStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # SSM patch management 
        maintenance_window = ssm.CfnMaintenanceWindow(
            self,
            "maintenance-window",
            cutoff=1,
            duration=2,
            name="vpm-maintenace-window",
            schedule="cron(0 2 ? * SUN *)",
            description=""
        )

        window_target = ssm.CfnMaintenanceWindowTarget(
            self,
            "window-target",
            resource_type="INSTANCE",
            targets=[
                ssm.CfnMaintenanceWindowTarget.TargetsProperty(
                    key="tag:PatchGroup",
                    values=["vpm-patch-group"]
                )
            ],
            window_id=maintenance_window.ref,
            description="",
            name="window-target"
        )

        ssm.CfnMaintenanceWindowTask(
            self,
            "patch-task",
            priority=1,
            task_arn="AWS-RunPatchBaseline",
            task_type="RUN_COMMAND",
            window_id=maintenance_window.ref,
            description="",
            max_concurrency="50%",
            max_errors="10%",
            name="",
            service_role_arn="",
            targets=[
                ssm.CfnMaintenanceWindowTask.TargetProperty(
                    key="WindowTargetIds",
                    values=[window_target.ref]
                )
            ],
            task_invocation_parameters=ssm.CfnMaintenanceWindowTask.TaskInvocationParametersProperty(
                maintenance_window_run_command_parameters=ssm.CfnMaintenanceWindowTask.MaintenanceWindowRunCommandParametersProperty(
                    parameters={
                        "Operation": ["Install"],
                        "RebootOption": ["RebootIfNeeded"]
                    }
                )
            )
        )
