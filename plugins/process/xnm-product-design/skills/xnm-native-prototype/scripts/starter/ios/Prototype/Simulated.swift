import Foundation
import Observation

/// Everything that a server would do stands in this file. Nothing leaves the device.
enum Net: String, CaseIterable, Identifiable {
    case ok, slow, fail, refuse, lost
    var id: String { rawValue }
}

enum Stand: String { case free, waiting, confirmed, refused, failed, noAnswer }

struct Tool: Identifiable, Hashable {
    let id: String
    let name: String
    let owner: String
}

@MainActor @Observable
final class Simulated {
    /// Invented content. Replace it with the content of the feature; never with real people.
    let tools = [
        Tool(id: "ladder", name: "Ladder, 3 m", owner: "Mira, house 4"),
        Tool(id: "drill", name: "Cordless drill", owner: "Jonas, house 11"),
        Tool(id: "cart", name: "Hand cart for heavy pots and bags of soil", owner: "Garden group"),
    ]
    var net = Net.ok
    var stands: [String: Stand] = [:]
    var log: [String] = []
    private var round = 0

    func note(_ what: String) { log.append("\(Int(Date.now.timeIntervalSince1970 * 1000)) \(what)") }

    func reset() {
        round += 1
        net = .ok
        stands = [:]
        log = []
    }

    /// A request is confirmed only when the answer says so. The limit for "no answer" is an assumption: ask engineering.
    func ask(_ tool: Tool) async {
        guard stands[tool.id] != .waiting else { return }
        let mine = round, now = net
        stands[tool.id] = .waiting
        note("ask \(tool.id), net \(now.rawValue)")
        let wait: Double = switch now { case .slow: 4; case .lost: 6; default: 0.6 }
        try? await Task.sleep(for: .seconds(wait))
        guard mine == round else { return }
        let answer: Stand = switch now {
        case .ok, .slow: .confirmed
        case .refuse: .refused
        case .fail: .failed
        case .lost: .noAnswer
        }
        stands[tool.id] = answer
        note("answer \(tool.id) \(answer.rawValue)")
    }
}
