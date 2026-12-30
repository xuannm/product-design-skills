package prototype.app

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.delay
import kotlinx.coroutines.withTimeoutOrNull

/** Everything that a server would do stands in this file. Nothing leaves the device. */
enum class Net { OK, SLOW, FAIL, REFUSE, LOST }

enum class Stand { FREE, WAITING, CONFIRMED, REFUSED, FAILED, NO_ANSWER }

data class Tool(val id: String, val name: String, val owner: String)

object Simulated {
    /** Invented content. Replace it with the content of the feature; never with real people. */
    val tools = listOf(
        Tool("ladder", "Ladder, 3 m", "Mira, house 4"),
        Tool("drill", "Cordless drill", "Jonas, house 11"),
        Tool("cart", "Hand cart for heavy pots and bags of soil", "Garden group"),
    )
    var net by mutableStateOf(Net.OK)
    val stands = mutableStateMapOf<String, Stand>()
    val log = mutableStateListOf<String>()

    fun note(what: String) { log.add("${System.currentTimeMillis()} $what") }

    fun reset() {
        net = Net.OK
        stands.clear()
        log.clear()
    }

    /** A request is confirmed only when the answer says so. The limit for "no answer" is an assumption: ask engineering. */
    suspend fun ask(tool: Tool) {
        if (stands[tool.id] == Stand.WAITING) return
        stands[tool.id] = Stand.WAITING
        note("ask ${tool.id}, net $net")
        val answer = withTimeoutOrNull(6000) {
            delay(if (net == Net.SLOW) 4000 else 600)
            when (net) {
                Net.OK, Net.SLOW -> Stand.CONFIRMED
                Net.REFUSE -> Stand.REFUSED
                Net.FAIL -> Stand.FAILED
                Net.LOST -> { delay(60_000); Stand.CONFIRMED }
            }
        } ?: Stand.NO_ANSWER
        if (stands[tool.id] == Stand.WAITING) stands[tool.id] = answer
        note("answer ${tool.id} $answer")
    }
}
