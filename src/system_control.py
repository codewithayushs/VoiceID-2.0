from src.youtube_control import control_youtube
import subprocess
import shutil
import psutil


APPLICATIONS = {
    "calculator": "gnome-calculator",
    "text editor": "gedit",
    "browser": "firefox",
    "file manager": "nautilus",
    "media player": "vlc"
}


def execute_system_command(text):

    text = text.lower().strip()
    youtube_response = control_youtube(text)

    if youtube_response:
        
        return youtube_response

    # Application control
    if "open" in text:

        for app_name, executable in APPLICATIONS.items():

            if app_name in text:

                if shutil.which(executable) is None:
                    return f"{app_name} is not installed."

                subprocess.Popen(
                    [executable],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )

                return f"Launching {app_name}."

    # RAM monitoring
    if "ram" in text or "memory" in text:

        memory = psutil.virtual_memory()

        total = memory.total / (1024 ** 3)
        available = memory.available / (1024 ** 3)

        return (
            f"Total RAM is {total:.2f} GiB. "
            f"Available RAM is {available:.2f} GiB. "
            f"Memory usage is {memory.percent}%."
        )

    # CPU monitoring
    if "cpu" in text or "processor" in text:

        usage = psutil.cpu_percent(interval=1)

        return f"Current CPU usage is {usage}%."

    # Storage monitoring
    if "storage" in text or "disk" in text:

        disk = psutil.disk_usage("/")

        available = disk.free / (1024 ** 3)

        return (
            f"Available Linux filesystem space "
            f"is {available:.2f} GiB."
        )

    # GPU monitoring
    if "gpu" in text:

        if shutil.which("nvidia-smi") is None:
            return "NVIDIA GPU information unavailable."

        try:
            result = subprocess.check_output(
                [
                    "nvidia-smi",
                    "--query-gpu=name,temperature.gpu,utilization.gpu",
                    "--format=csv,noheader"
                ],
                text=True,
                timeout=5
            )

            return result.strip()

        except (subprocess.SubprocessError, OSError):
            return "Unable to retrieve GPU information."

    return "This command is not supported yet."
