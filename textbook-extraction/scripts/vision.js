// Local macOS Vision request. argv contains only a rendered page path.
ObjC.import("Vision")
function run(argv) {
    const req = $.VNRecognizeTextRequest.alloc.init
    req.recognitionLevel = 0
    req.recognitionLanguages = ["zh-Hans", "en-US", "zh-Hant"]
    req.usesLanguageCorrection = false
    const handler = $.VNImageRequestHandler.alloc.initWithURLOptions(
        $.NSURL.fileURLWithPath(argv[0]), $({}))
    const error = Ref()
    const requests = $.NSMutableArray.alloc.init
    requests.addObject(req)
    if (!handler.performRequestsError(requests, error))
        throw Error(ObjC.unwrap(error[0].localizedDescription))
    const lines = []
    for (let i = 0; i < req.results.count; i++) {
        const obs = req.results.objectAtIndex(i)
        const result = obs.topCandidates(1).firstObject
        const box = obs.boundingBox
        lines.push([ObjC.unwrap(result.string), result.confidence,
                    box.origin.x, box.origin.y, box.size.width, box.size.height])
    }
    return JSON.stringify(lines)
}
