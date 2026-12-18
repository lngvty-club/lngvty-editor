// mask_frames <dir>: for every f*.jpg in dir writes m*.png (foreground mask), black if nothing found
import Vision; import CoreImage; import Foundation
let d=CommandLine.arguments[1]; let ctx=CIContext()
for n in try FileManager.default.contentsOfDirectory(atPath:d).filter({$0.hasPrefix("f")&&$0.hasSuffix(".jpg")}).sorted(){ try autoreleasepool{
 let img=CIImage(contentsOf:URL(fileURLWithPath:d+"/"+n))!; let h=VNImageRequestHandler(ciImage:img); let r=VNGenerateForegroundInstanceMaskRequest(); try h.perform([r])
 var m=CIImage(color:.black).cropped(to:img.extent)
 let pr=VNGeneratePersonSegmentationRequest(); pr.qualityLevel = .accurate; pr.outputPixelFormat=kCVPixelFormatType_OneComponent8; try h.perform([pr])
 if CommandLine.arguments.count<3, let o=r.results?.first{ m=CIImage(cvPixelBuffer:try o.generateScaledMaskForImage(forInstances:o.allInstances,from:h)) } else {print("none",n)}
 if let pb=pr.results?.first?.pixelBuffer{ var p=CIImage(cvPixelBuffer:pb); p=p.transformed(by:CGAffineTransform(scaleX:img.extent.width/p.extent.width,y:img.extent.height/p.extent.height)); m=p.applyingFilter("CIMaximumCompositing",parameters:["inputBackgroundImage":m]) }
 try ctx.writePNGRepresentation(of:m,to:URL(fileURLWithPath:d+"/m"+n.dropFirst().replacingOccurrences(of:".jpg",with:".png")),format:.L8,colorSpace:CGColorSpaceCreateDeviceGray()) } }
