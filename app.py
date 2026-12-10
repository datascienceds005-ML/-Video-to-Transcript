import os
import subprocess
import tempfile
import gradio as gr
from faster_whisper import WhisperModel

# -------------------------------------------------------------------
# Model configuration (CPU-only, int8 quantized for low RAM usage)
# -------------------------------------------------------------------
MODEL_SIZE = "base"          # "base" is a good balance for 16 GB CPU Spaces
DEVICE = "cpu"
COMPUTE_TYPE = "int8"

# Load the model once at startup. Hugging Face Spaces keep the process alive,
# so subsequent requests reuse the already-loaded model.
model = WhisperModel(
    MODEL_SIZE,
    device=DEVICE,
    compute_type=COMPUTE_TYPE,
)

# -------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------
def get_video_duration(file_path: str) -> float:
    """
    Return the duration of a media file in seconds using ffprobe.
    Raises RuntimeError if ffprobe fails.
    """
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path,
    ]
    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {result.stderr.strip()}")
    try:
        return float(result.stdout.strip())
    except ValueError:
        raise RuntimeError("Could not parse video duration.")


def extract_audio(video_path: str, wav_path: str) -> None:
    """
    Extract a 16 kHz mono WAV from the given video using ffmpeg.
    Raises RuntimeError if ffmpeg fails.
    """
    cmd = [
        "ffmpeg",
        "-y",                    # overwrite output
        "-i", video_path,
        "-vn",                   # no video
        "-acodec", "pcm_s16le",  # 16-bit PCM
        "-ar", "16000",          # 16 kHz sample rate
        "-ac", "1",              # mono
        wav_path,
    ]
    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {result.stderr.strip()}")


# -------------------------------------------------------------------
# Main transcription function
# -------------------------------------------------------------------
def transcribe_video(video_file):
    """
    Gradio callback: validate, extract audio, transcribe, clean up.
    """
    if video_file is None:
        return "⚠️ Please upload a video file first."

    video_path = video_file  # Gradio gives a temporary file path

    # --- 1. Validate duration -------------------------------------------------
    try:
        duration = get_video_duration(video_path)
    except Exception as exc:
        return f"❌ Could not read the video file: {exc}"

    if duration > 120:  # 2 minutes
        return (
            f"❌ Video is {duration:.0f} seconds long. "
            "Please upload a clip of 2 minutes or less."
        )

    # --- 2. Prepare temporary WAV path ---------------------------------------
    tmp_wav = None
    try:
        tmp_fd, tmp_wav = tempfile.mkstemp(suffix=".wav")
        os.close(tmp_fd)

        # --- 3. Extract audio -------------------------------------------------
        extract_audio(video_path, tmp_wav)

        # --- 4. Transcribe (auto language detection) --------------------------
        # By not passing `language`, faster-whisper automatically detects
        # the spoken language.
        segments, info = model.transcribe(
            tmp_wav,
            beam_size=5,
            vad_filter=True,  # skip silence for better results
        )

        transcript = " ".join(segment.text.strip() for segment in segments).strip()

        if not transcript:
            return "⚠️ No speech detected in the video."

        detected = getattr(info, "language", None)
        lang_note = f" (detected language: {detected})" if detected else ""
        return f"✅ Transcript{lang_note}:\n\n{transcript}"

    except Exception as exc:
        return f"❌ Transcription failed: {exc}"

    finally:
        # --- 5. Cleanup -------------------------------------------------------
        if tmp_wav and os.path.exists(tmp_wav):
            try:
                os.unlink(tmp_wav)
            except OSError:
                pass


# -------------------------------------------------------------------
# Gradio UI
# -------------------------------------------------------------------
with gr.Blocks(title="Video to Transcript") as demo:
    gr.Markdown(
        """
        # 🎬 Video to Transcript
        Upload a **1–2 minute** video. The audio will be transcribed in **any language**
        with automatic language detection, and the result will appear in the box below.
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            video_input = gr.File(
                label="Upload Video (MP4, MOV, MKV, etc.)",
                file_types=[".mp4", ".mov", ".mkv", ".webm", ".avi"],
                type="filepath",
            )
            transcribe_btn = gr.Button("Transcribe", variant="primary")

        with gr.Column(scale=2):
            transcript_output = gr.Textbox(
                label="Transcript",
                lines=18,
                max_lines=30,
                placeholder="Your transcript will appear here…",
                show_copy_button=True,
            )

    transcribe_btn.click(
        fn=transcribe_video,
        inputs=video_input,
        outputs=transcript_output,
    )

# Queue keeps requests serialized – important on a shared CPU Space.
demo.queue()
demo.launch()
