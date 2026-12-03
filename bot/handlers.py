import os

from telegram import Update

from telegram.ext import (
    ContextTypes,
    CommandHandler,
    MessageHandler,
    filters
)

from bot.states import WAITING_FOR_JD

from services.pdf_service import extract_text_from_pdf

from services.resume_analyzer import analyze_resume


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data.clear()

    await update.message.reply_text(
        "Welcome to the AI Resume Analyzer!\n\n"
        "Upload your resume in PDF format to get started."
    )


async def handle_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):

    document = update.message.document

    if not document:
        return

    if document.mime_type != "application/pdf":
        await update.message.reply_text(
            "Please upload a PDF resume."
        )
        return

    if document.file_size and document.file_size > 10 * 1024 * 1024:
        await update.message.reply_text(
            "The PDF is too large. Please upload a PDF under 10 MB."
        )
        return

    await update.message.reply_text(
        "Resume received. Extracting text..."
    )

    os.makedirs("temp", exist_ok=True)

    file = await document.get_file()

    pdf_path = os.path.join(
        "temp",
        f"{update.effective_user.id}_resume.pdf"
    )

    await file.download_to_drive(pdf_path)

    try:

        resume_text = extract_text_from_pdf(pdf_path)

        if not resume_text.strip():
            await update.message.reply_text(
                "I couldn't extract text from this PDF. "
                "Please upload a text-based PDF."
            )
            return

        context.user_data["resume_text"] = resume_text

        context.user_data["state"] = WAITING_FOR_JD

        await update.message.reply_text(
            "Resume text extracted successfully!\n\n"
            "Now send the Job Description (JD) as text."
        )

    except Exception as e:

        print("PDF processing error:", e)

        await update.message.reply_text(
            "Unable to process the PDF. Please try another file."
        )

    finally:

        if os.path.exists(pdf_path):
            os.remove(pdf_path)


async def handle_jd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if context.user_data.get("state") != WAITING_FOR_JD:
        return

    resume_text = context.user_data.get("resume_text")

    if not resume_text:
        await update.message.reply_text(
            "Please upload your resume first using /start."
        )
        return

    job_description = update.message.text

    if not job_description or not job_description.strip():
        await update.message.reply_text(
            "Please send a valid Job Description."
        )
        return

    context.user_data["state"] = "analyzing"

    await update.message.reply_text(
        "Analyzing your resume against the JD. Please wait..."
    )

    try:

        # Generate resume analysis
        analysis = analyze_resume(
            resume_text,
            job_description
        )

        # Extract only text from API response
        if isinstance(analysis, list):

            analysis = "\n".join(
                item["text"]
                for item in analysis
                if isinstance(item, dict)
                and item.get("type") == "text"
                and isinstance(item.get("text"), str)
            )

        elif isinstance(analysis, dict):

            analysis = analysis.get("text", "")

        # Ensure the result is text
        if not isinstance(analysis, str) or not analysis.strip():
            raise ValueError("No analysis text received from AI.")

        # Save analysis details
        context.user_data["state"] = "analysis_completed"

        context.user_data["job_description"] = job_description

        context.user_data["analysis"] = analysis

        # Send analysis report
        await update.message.reply_text(
            analysis[:4000]
        )

        # Send goodbye message LAST
        await update.message.reply_text(
            "Thank you for using AI Resume Analyzer! 👋\n\n"
            "Goodbye! Type /start whenever you need "
            "another resume analysis."
        )

    except Exception as e:

        print("Analysis error:", e)

        context.user_data["state"] = WAITING_FOR_JD

        await update.message.reply_text(
            "Analysis failed. Please try sending the JD again."
        )


async def handle_followup(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if context.user_data.get("state") != "analysis_completed":
        return

    await update.message.reply_text(
        "Follow-up questions will be connected in the next step."
    )


def get_handlers():

    return [

        CommandHandler("start", start),

        MessageHandler(
            filters.Document.PDF,
            handle_pdf
        ),

        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_jd
        )

    ]