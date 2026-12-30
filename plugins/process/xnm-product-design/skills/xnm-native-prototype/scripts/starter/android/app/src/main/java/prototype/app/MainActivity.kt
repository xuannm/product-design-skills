package prototype.app

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.clickable
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.ListItem
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        // Open a state directly: adb shell am start -n __ID__/prototype.app.MainActivity --es screen drill --es net REFUSE
        val start = intent.getStringExtra("screen") ?: "list"
        intent.getStringExtra("net")?.let { name -> Net.entries.find { it.name == name }?.let { Simulated.net = it } }
        setContent {
            MaterialTheme(if (isSystemInDarkTheme()) darkColorScheme() else lightColorScheme()) { App(start) }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun App(start: String) {
    var screen by rememberSaveable { mutableStateOf(start) }
    val scope = rememberCoroutineScope()
    val tool = Simulated.tools.find { it.id == screen }
    val go = { to: String -> Simulated.note("screen $to"); screen = to }
    BackHandler(enabled = screen != "list") { go("list") }
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(tool?.name ?: if (screen == "info") "About this prototype" else "__NAME__", Modifier.semantics { heading() }) },
                navigationIcon = { if (screen != "list") TextButton({ go("list") }) { Text("Back") } },
                actions = { if (screen == "list") TextButton({ go("info") }) { Text("Prototype") } },
            )
        },
    ) { inner ->
        val place = Modifier.padding(inner).fillMaxSize()
        when {
            tool != null -> ToolScreen(tool, place) { scope.launch { Simulated.ask(tool) } }
            screen == "info" -> InfoScreen(place)
            else -> ListScreen(place, go)
        }
    }
}

@Composable
fun ListScreen(modifier: Modifier, open: (String) -> Unit) {
    LazyColumn(modifier) {
        items(Simulated.tools, key = { it.id }) { tool ->
            ListItem(
                headlineContent = { Text(tool.name) },
                supportingContent = { Text(short(Simulated.stands[tool.id]) ?: tool.owner) },
                modifier = Modifier.clickable { open(tool.id) },
            )
            HorizontalDivider()
        }
    }
}

@Composable
fun ToolScreen(tool: Tool, modifier: Modifier, ask: () -> Unit) {
    val stand = Simulated.stands[tool.id] ?: Stand.FREE
    Column(modifier.verticalScroll(rememberScrollState()).padding(16.dp), Arrangement.spacedBy(16.dp)) {
        Text("Lent by ${tool.owner}", style = MaterialTheme.typography.bodyLarge)
        Text(message(stand, tool), Modifier.semantics { liveRegion = LiveRegionMode.Polite }, style = MaterialTheme.typography.bodyLarge)
        when (stand) {
            Stand.FREE -> Wide("Ask to borrow", true, ask)
            Stand.WAITING -> Wide("Waiting for an answer", false, ask)
            Stand.FAILED -> Wide("Ask again", true, ask)
            else -> Unit
        }
    }
}

@Composable
private fun Wide(label: String, enabled: Boolean, act: () -> Unit) =
    Button(act, Modifier.fillMaxWidth().heightIn(min = 48.dp), enabled) { Text(label) }

/** What the moderator needs. It is no part of the product. */
@Composable
fun InfoScreen(modifier: Modifier) {
    val context = LocalContext.current
    Column(modifier.verticalScroll(rememberScrollState()).padding(16.dp), Arrangement.spacedBy(8.dp)) {
        Text("Build __BUILD__. All content and all answers are simulated; nothing leaves this device.")
        Text("The next answer", Modifier.semantics { heading() }, style = MaterialTheme.typography.titleMedium)
        Net.entries.forEach { net ->
            ListItem(
                headlineContent = { Text(net.name.lowercase()) },
                leadingContent = { RadioButton(Simulated.net == net, null) },
                modifier = Modifier.clickable { Simulated.net = net },
            )
        }
        Wide("Start again from the beginning", true) { Simulated.reset() }
        Wide("Give out the log, ${Simulated.log.size} entries", Simulated.log.isNotEmpty()) {
            val send = Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, Simulated.log.joinToString("\n"))
            context.startActivity(Intent.createChooser(send, null))
        }
    }
}

fun short(stand: Stand?): String? = when (stand) {
    Stand.WAITING -> "Asked, no answer yet"
    Stand.CONFIRMED -> "Yours to pick up"
    Stand.REFUSED -> "Not available"
    Stand.FAILED -> "The request was not sent"
    Stand.NO_ANSWER -> "Not known whether it arrived"
    else -> null
}

fun message(stand: Stand, tool: Tool): String = when (stand) {
    Stand.FREE -> "Free today."
    Stand.WAITING -> "Your request is on its way."
    Stand.CONFIRMED -> "Confirmed. Pick it up from ${tool.owner} today."
    Stand.REFUSED -> "Somebody else has it until tomorrow. Nothing was reserved for you."
    Stand.FAILED -> "The request was not sent. You can ask again."
    Stand.NO_ANSWER -> "No answer came, so it is not known whether the request arrived. Ask ${tool.owner} before you ask a second time."
}
