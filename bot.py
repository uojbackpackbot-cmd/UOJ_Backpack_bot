from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# 🔐 PUT YOUR BOT TOKEN HERE (DO NOT SHARE IT)
import os
TOKEN = os.getenv("BOT_TOKEN")



# ================= START =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 Statistics", callback_data="STAT")],
        [InlineKeyboardButton("⚛️ Physics", callback_data="PHY")],
        [InlineKeyboardButton("🧪 Chemistry", callback_data="CHE")]
    ]

    await update.message.reply_text(
        "Welcome to UOJ_Backpack_bot 🎒\n\nSelect your subject:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ================= BUTTON HANDLER =================
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # ---------- STATISTICS ----------
    if query.data == "STAT":
        keyboard = [
            [InlineKeyboardButton("3M", callback_data="STAT_3M")],
            [InlineKeyboardButton("4M", callback_data="STAT_4M")],
            [InlineKeyboardButton("4X", callback_data="STAT_4X")]
        ]
        await query.edit_message_text(
            "📊 Statistics\nSelect option:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= STATISTICS 4X =================
    elif query.data == "STAT_4X":
        keyboard = [
            [InlineKeyboardButton("MATLAB", callback_data="S4X_MATLAB")],
            [InlineKeyboardButton("Applied Multivariate Analysis (Real World Data)", callback_data="S4X_MULTI")],
            [InlineKeyboardButton("Actuarial Mathematics", callback_data="S4X_ACT")],
            [InlineKeyboardButton("Financial Mathematics", callback_data="S4X_FIN")]
        ]
        await query.edit_message_text(
            "📊 Statistics – 4X\nSelect a course:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ---------- PHYSICS ----------
    elif query.data == "PHY":
        keyboard = [
            [InlineKeyboardButton("3M", callback_data="PHY_3M")],
            [InlineKeyboardButton("4M", callback_data="PHY_4M")],
            [InlineKeyboardButton("4X", callback_data="PHY_4X")],
            [InlineKeyboardButton("🔬 Physics Practicals", callback_data="PHY_PRACT")]
        ]
        await query.edit_message_text(
            "⚛️ Physics\nSelect option:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= PHYSICS 3M =================
    elif query.data == "PHY_3M":
        keyboard = [
            [InlineKeyboardButton("Medical Physics", callback_data="P3M_MED")],
            [InlineKeyboardButton("Modern Physics", callback_data="P3M_MOD")],
            [InlineKeyboardButton("Instrumentation & Materials Characterization Techniques", callback_data="P3M_INST")],
            [InlineKeyboardButton("Advanced Electronics", callback_data="P3M_ADV")],
            [InlineKeyboardButton("Classical Mechanics & Relativity", callback_data="P3M_CM")]
        ]
        await query.edit_message_text(
            "⚛️ Physics – 3M\nSelect a topic:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= PHYSICS 4M =================
    elif query.data == "PHY_4M":
        keyboard = [
            [InlineKeyboardButton("Advanced Electromagnetics", callback_data="P4M_EM")],
            [InlineKeyboardButton("Laser Physics", callback_data="P4M_LASER")],
            [InlineKeyboardButton("Particle Physics", callback_data="P4M_PART")],
            [InlineKeyboardButton("Nuclear Physics", callback_data="P4M_NUC")]
        ]
        await query.edit_message_text(
            "⚛️ Physics – 4M\nSelect a topic:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= PHYSICS 4X =================
    elif query.data == "PHY_4X":
        keyboard = [
            [InlineKeyboardButton("Thermodynamics", callback_data="P4X_THERMO")],
            [InlineKeyboardButton("Applied Electronics", callback_data="P4X_APP")],
            [InlineKeyboardButton("Ceramic", callback_data="P4X_CER")],
            [InlineKeyboardButton("Polymer", callback_data="P4X_POLY")],
            [InlineKeyboardButton("Semiconductors", callback_data="P4X_SEMI")],
            [InlineKeyboardButton("Workshop", callback_data="P4X_WORK")],
            [InlineKeyboardButton("⭐ Common Courses", callback_data="COMMON")]
        ]
        await query.edit_message_text(
            "⚛️ Physics – 4X\nSelect a course:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ---------- CHEMISTRY ----------
    elif query.data == "CHE":
        keyboard = [
            [InlineKeyboardButton("3M", callback_data="CHE_3M")],
            [InlineKeyboardButton("4M", callback_data="CHE_4M")],
            [InlineKeyboardButton("4X", callback_data="CHE_4X")],
            [InlineKeyboardButton("🧪 Chemistry Practicals", callback_data="CHE_PRACT")]
        ]
        await query.edit_message_text(
            "🧪 Chemistry\nSelect option:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= CHEMISTRY 3M =================
    elif query.data == "CHE_3M":
        keyboard = [
            [InlineKeyboardButton(
                "Advanced Spectroscopic Techniques in Inorganic Chemistry",
                callback_data="C3M_SPEC"
            )],
            [InlineKeyboardButton(
                "Molecular Symmetry, Group Theory & Diffraction Methods",
                callback_data="C3M_SYM"
            )],
            [InlineKeyboardButton("Advanced Organic Chemistry I", callback_data="C3M_ORG1")],
            [InlineKeyboardButton("Advanced Organic Chemistry II", callback_data="C3M_ORG2")],
            [InlineKeyboardButton("Advanced Inorganic Chemistry Laboratory", callback_data="C3M_INLAB")],
            [InlineKeyboardButton("Advanced Physical Chemistry Laboratory", callback_data="C3M_PHYLAB")],
            [InlineKeyboardButton("Advanced Organic Chemistry Laboratory", callback_data="C3M_ORGLAB")]
        ]
        await query.edit_message_text(
            "🧪 Chemistry – 3M\nSelect a topic:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= CHEMISTRY 4M =================
    elif query.data == "CHE_4M":
        keyboard = [
            [InlineKeyboardButton(
                "Advanced Coordination & Organometallic Chemistry",
                callback_data="C4M_COORD"
            )],
            [InlineKeyboardButton(
                "Advanced Nuclear, Bioinorganic & Supramolecular Chemistry",
                callback_data="C4M_NUC"
            )],
            [InlineKeyboardButton("Inorganic Material Chemistry", callback_data="C4M_MAT")],
            [InlineKeyboardButton(
                "Statistical Thermodynamics & Electrochemistry",
                callback_data="C4M_STAT"
            )],
            [InlineKeyboardButton(
                "Quantum Chemistry & Reaction Dynamics",
                callback_data="C4M_QUANT"
            )],
            [InlineKeyboardButton(
                "Thermodynamics, Surface Chemistry & Macromolecules",
                callback_data="C4M_THERMO"
            )],
            [InlineKeyboardButton("Advanced Organic Chemistry III", callback_data="C4M_ORG3")],
            [InlineKeyboardButton("Advanced Organic Chemistry IV", callback_data="C4M_ORG4")]
        ]
        await query.edit_message_text(
            "🧪 Chemistry – 4M\nSelect a topic:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ================= CHEMISTRY 4X =================
    elif query.data == "CHE_4X":
        keyboard = [
            [InlineKeyboardButton("Advanced Analytical Chemistry", callback_data="C4X_ANAL")],
            [InlineKeyboardButton("Advanced Polymer Chemistry", callback_data="C4X_POLY")],
            [InlineKeyboardButton("Industrial Chemistry", callback_data="C4X_IND")],
            [InlineKeyboardButton("Environmental Chemistry", callback_data="C4X_ENV")]
        ]
        await query.edit_message_text(
            "🧪 Chemistry – 4X\nSelect a course:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ---------- CHEMISTRY PRACTICALS ----------
    elif query.data == "CHE_PRACT":
        await query.edit_message_text(
            "🧪 Chemistry Practicals\n\n(Practical reports will be added here)"
        )



    # ---------- COMMON COURSES ----------
    elif query.data == "COMMON":
        keyboard = [
            [InlineKeyboardButton("Industrial Management", callback_data="CC_IM")],
            [InlineKeyboardButton("Database Management", callback_data="CC_DB")],
            [InlineKeyboardButton("Human Resource Management", callback_data="CC_HRM")],
            [InlineKeyboardButton("Entrepreneurship", callback_data="CC_ENT")]
        ]
        await query.edit_message_text(
            "⭐ Common Courses\nSelect a subject:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ---------- PRACTICALS ----------
    elif query.data == "PHY_PRACT":
        await query.edit_message_text("🔬 Physics Practicals\n(Reports will be added here)")

    elif query.data == "CHE_PRACT":
        await query.edit_message_text("🧪 Chemistry Practicals\n(Reports will be added here)")


# ================= RUN =================
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.run_polling()
