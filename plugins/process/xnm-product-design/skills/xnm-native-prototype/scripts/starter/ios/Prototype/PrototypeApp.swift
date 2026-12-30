import SwiftUI

@main
struct PrototypeApp: App {
    @State private var simulated = Simulated()
    @State private var path: [String]

    /// Open a state directly, with launch arguments: -screen drill -net refuse
    init() {
        let given = UserDefaults.standard
        _path = State(initialValue: given.string(forKey: "screen").map { [$0] } ?? [])
        let start = Simulated()
        start.net = given.string(forKey: "net").flatMap(Net.init(rawValue:)) ?? .ok
        _simulated = State(initialValue: start)
    }

    var body: some Scene {
        WindowGroup {
            NavigationStack(path: $path) {
                ListScreen()
                    .navigationDestination(for: String.self) { id in
                        if let tool = simulated.tools.first(where: { $0.id == id }) { ToolScreen(tool: tool) } else { InfoScreen() }
                    }
            }
            .environment(simulated)
            .onChange(of: path) { _, now in simulated.note("screen \(now.last ?? "list")") }
        }
    }
}

struct ListScreen: View {
    @Environment(Simulated.self) private var simulated

    var body: some View {
        List(simulated.tools) { tool in
            NavigationLink(value: tool.id) {
                VStack(alignment: .leading) {
                    Text(tool.name)
                    Text(simulated.stands[tool.id]?.short ?? tool.owner).font(.subheadline).foregroundStyle(.secondary)
                }
            }
        }
        .navigationTitle("__NAME__")
        .toolbar { NavigationLink("Prototype", value: "info") }
    }
}

struct ToolScreen: View {
    @Environment(Simulated.self) private var simulated
    let tool: Tool

    var body: some View {
        let stand = simulated.stands[tool.id] ?? .free
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {
                Text("Lent by \(tool.owner)")
                Text(stand.message(tool))
                switch stand {
                case .free: button("Ask to borrow")
                case .waiting: button("Waiting for an answer").disabled(true)
                case .failed: button("Ask again")
                default: EmptyView()
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding()
        }
        .navigationTitle(tool.name)
        .navigationBarTitleDisplayMode(.inline)
        .onChange(of: stand) { _, now in AccessibilityNotification.Announcement(now.message(tool)).post() }
    }

    private func button(_ label: String) -> some View {
        Button { Task { await simulated.ask(tool) } } label: { Text(label).frame(maxWidth: .infinity, minHeight: 32) }
            .buttonStyle(.borderedProminent)
    }
}

/// What the moderator needs. It is no part of the product.
struct InfoScreen: View {
    @Environment(Simulated.self) private var simulated

    var body: some View {
        @Bindable var simulated = simulated
        Form {
            Text("Build __BUILD__. All content and all answers are simulated; nothing leaves this device.")
            Picker("The next answer", selection: $simulated.net) {
                ForEach(Net.allCases) { Text($0.rawValue).tag($0) }
            }
            .pickerStyle(.inline)
            Button("Start again from the beginning") { simulated.reset() }
            LabeledContent("Entries in the log", value: "\(simulated.log.count)")
            ShareLink("Give out the log", item: simulated.log.joined(separator: "\n"))
        }
        .navigationTitle("About this prototype")
        .navigationBarTitleDisplayMode(.inline)
    }
}

extension Stand {
    var short: String? {
        switch self {
        case .free: nil
        case .waiting: "Asked, no answer yet"
        case .confirmed: "Yours to pick up"
        case .refused: "Not available"
        case .failed: "The request was not sent"
        case .noAnswer: "Not known whether it arrived"
        }
    }

    func message(_ tool: Tool) -> String {
        switch self {
        case .free: "Free today."
        case .waiting: "Your request is on its way."
        case .confirmed: "Confirmed. Pick it up from \(tool.owner) today."
        case .refused: "Somebody else has it until tomorrow. Nothing was reserved for you."
        case .failed: "The request was not sent. You can ask again."
        case .noAnswer: "No answer came, so it is not known whether the request arrived. Ask \(tool.owner) before you ask a second time."
        }
    }
}
