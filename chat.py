import language_tool_python
from telegram import Bot, Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "1235456781290:AlBrAEJx9kdfjskdjfksjdfkujsdfksdjfm"

tool = language_tool_python.LanguageTool('es')

async def corregir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text
    errores = tool.check(texto)

    if not errores:
        await update.message.reply_text(" No encontré errores. ¡Excelente!")
        return

    texto_corregido = tool.correct(texto)

    ortografia = []
    puntuacion = []
    gramatica = []

    for error in errores:
        categoria = error.ruleIssueType

        explicacion = f"• {error.context}\n  ➜ {error.message}\n"

        if categoria == "misspelling":
            ortografia.append(explicacion)

        elif categoria == "typographical":
            puntuacion.append(explicacion)

        else:
            gramatica.append(explicacion)

    respuesta = "Texto corregido:\n"
    respuesta += texto_corregido + "\n\n"

    if ortografia:
        respuesta += " ERRORES DE ORTOGRAFÍA (orden incorrecto de letras):\n"
        respuesta += "\n".join(ortografia) + "\n\n"

    if puntuacion:
        respuesta += " ERRORES DE PUNTUACIÓN:\n"
        respuesta += "\n".join(puntuacion) + "\n\n"

    if gramatica:
        respuesta += " ERRORES GRAMATICALES:\n"
        respuesta += "\n".join(gramatica) + "\n\n"

    await update.message.reply_text(respuesta)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, corregir))

print("Bot activo...")
app.run_polling()

