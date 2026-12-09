"""Authored computer vision and time-series entry lessons."""
from advanced_authoring import author, optional_example

def run():
    author('specialized','image-processing-pixels-and-channels',
      title='Image processing: pixels, channels and measurement contracts',
      intro='An image is a sampled spatial signal stored in an array. Pixel values are measurements under a color encoding, not automatically physical light intensity. Correct image learning begins with dtype, range, channel order, geometry and acquisition context.',
      objective='inspect image shape and range, convert numeric types safely and preserve channel and spatial semantics.',
      why='Image files hide decoding, orientation and color details behind a convenient display. A model sees the resulting numbers, so a visually plausible picture can still be represented incorrectly for its preprocessing contract.',
      use='A camera-inspection model may receive RGB photos at training time and BGR frames or different exposure at inference. Those changes can alter predictions even when the application calls both arrays images.',
      intuition='A pixel is a location with one or more channel measurements. An array shape tells you how locations and channels are arranged, while metadata tells you how those values should be interpreted.',
      theory='Grayscale commonly uses height-by-width; color arrays often use height-by-width-by-channels, while neural frameworks may expect channel-first batches. Unsigned eight-bit data wrap on overflow, so convert before arithmetic. Scaling by 255 maps ordinary eight-bit codes into a numerical unit range but does not linearize sRGB light response. Resizing interpolates samples and changes geometry; categorical masks require nearest-neighbor-style handling rather than smooth class blending. EXIF orientation and alpha channels need explicit policies. Split images by subject, scene or acquisition session where near-duplicates would otherwise leak across sets.',
      math=r'For an eight-bit channel code v, numerical scaling is $u=v/255$. A simplified linear channel combination is $g=\sum_c a_cu_c$ with weights summing to one. This is an arithmetic demonstration, not a claim that arbitrary encoded RGB averages equal physical luminance.',
      symbols=r'v is an integer channel code from zero through 255, u a floating scaled value, c a channel index, a_c a selected mixing weight and g the resulting scalar. H,W,C denote height, width and channel count; batch size adds another axis.',
      derive='Decode the file, apply orientation policy, inspect channels and dtype, convert to floating point, then scale according to the model specification. For a channel mixture, multiply each channel by its coefficient and sum only over the channel axis. Keep spatial axes unchanged unless an explicit geometric transformation is applied.',
      numeric='An RGB pixel [255,128,0] scales to [1,128/255,0]. Its simple channel mean is 383/765, about 0.5007. In uint8 arithmetic, 250+10 wraps to four; after floating conversion it correctly gives 260.',
      code='''pixel=[255,128,0]
scaled=[v/255 for v in pixel]
assert scaled[0]==1. and scaled[2]==0.
assert abs(sum(scaled)/3-383/765)<1e-12
assert ((250+10)%256)==4''',
      numpy='''import numpy as np
image=np.array([[[255,128,0],[0,0,255]]],dtype=np.uint8)
floating=image.astype(np.float32)/255.
assert image.shape==(1,2,3) and floating.dtype==np.float32
assert 0<=floating.min()<=floating.max()<=1
channel_first=np.transpose(floating,(2,0,1))
assert channel_first.shape==(3,1,2)
assert (np.array([250],dtype=np.uint8).astype(float)+10)[0]==260.''',
      framework=optional_example('Pillow decodes and constructs images; convert channels explicitly. File loading additionally needs orientation and malformed-input handling.','''from PIL import Image
import numpy as np
image=Image.fromarray(np.array([[[255,0,0],[0,255,0]]],dtype=np.uint8),mode='RGB')
assert image.size==(2,1) and np.asarray(image).shape==(1,2,3)'''),
      output='The checks validate numeric range, channel layout and conversion order on synthetic pixels. They do not evaluate a camera model or establish a physically accurate color conversion.',
      visual='file + metadata -> decode / orient -> channel policy -> float / scale -> geometry -> model tensor',
      practical='Store resize, color, normalization and orientation rules with the model. Compare acquisition distributions and inspect images after transformation. Keep masks aligned with image geometry.',
      assumptions='The core values are ordinary eight-bit RGB codes with no alpha. Real medical, satellite or high-dynamic-range images require different range and calibration rules.',
      advantages='Explicit array contracts make image bugs reproducible. Small pixel tests catch channel and overflow errors before training.',
      limits='Numerical normalization cannot remove lighting, sensor or domain differences. Resizing may discard small objects or introduce artifacts.',
      mistakes='Doing subtraction in unsigned integers, swapping RGB and BGR, silently dropping alpha and interpolating class masks as continuous images change data meaning.',
      compare='Display-oriented image processing emphasizes appearance; model preprocessing must preserve the exact training/inference contract and task-relevant geometry.',
      exercise='Transpose an H-by-W-by-C array to C-by-H-by-W and back. Answer: use axis orders (2,0,1) and (1,2,0), then assert exact equality of values and shape.',
      problem='How many scalar channel values are in a 32-by-32 RGB image? Answer: 32*32*3=3072. Float32 storage takes 12288 bytes before container or batch overhead.',
      quiz='Does dividing sRGB codes by 255 convert them to physical linear light intensity? A: yes; B: no. Answer B. It rescales codes; transfer-function decoding is a separate operation.',
      project='Build an image-inspection CLI for local licensed images. Deliver shape/range reports, channel and orientation policies, before/after thumbnails and tests for grayscale, RGB and alpha inputs. Keep synthetic arrays as reproducible smoke fixtures.',
      interview='Why convert dtype before subtraction? Answer: unsigned arithmetic can wrap. Why group image splits? Answer: near-duplicate scenes can make random row splits overly optimistic.',
      summary='Pixels need range, dtype, channel, color and geometry definitions. Preserve those definitions across ingestion, training and inference.',
      refs=[('Pillow image concepts','https://pillow.readthedocs.io/en/stable/handbook/concepts.html'),('NumPy data types','https://numpy.org/doc/stable/user/basics.types.html')])

    author('specialized','convolution-kernels-and-pooling',
      title='Convolution, kernels and pooling on image grids',
      intro='Local image operators combine nearby pixels using shared rules. A kernel can detect changes or smooth noise; pooling summarizes a neighborhood. We calculate a two-dimensional response and distinguish a learned convolutional filter from a fixed image-processing operator.',
      objective='compute a valid 2D kernel response, explain receptive fields and compare average with maximum pooling.',
      why='Images contain local structure such as edges and textures. Reusing one neighborhood operation across the grid extracts that structure with fewer parameters than unrestricted dense pixel connections.',
      use='A defect detector may need local contrast rather than overall brightness. A smoothing kernel can reduce noise but also erase tiny defects, so preprocessing must be evaluated against the actual inspection objective.',
      intuition='Place a small stencil over a patch, multiply matching entries and add. Move the stencil to build a response map. Pooling replaces a patch with one summary rather than learning a weighted detector.',
      theory='Deep-learning convolution usually means cross-correlation without flipping the kernel. A valid operation uses only complete placements; padding adds border assumptions. Stride changes sampling density and may discard information. Receptive field is the input region influencing an output, growing across stacked local layers. Max pooling retains the largest local response, while average pooling preserves an average level. Neither universally provides exact shift invariance. Multi-channel filters sum contributions across input channels before producing one output-channel value. Gradients for shared filter entries sum contributions from every placement.',
      math=r'$Y_{ij}=\sum_{a=0}^{K_h-1}\sum_{b=0}^{K_w-1}W_{ab}X_{i+a,j+b}$ for a single valid channel. Mean pooling is $|P|^{-1}\sum_{u\in P}u$ and max pooling is $\max_{u\in P}u$.',
      symbols=r'X is the input grid, W kernel coefficients, Y response grid, i,j output coordinates and a,b kernel offsets. K_h,K_w are kernel height and width. P is the set of values in a pooling patch. The displayed operator omits bias and extra channels for clarity.',
      derive='Choose one complete input patch and align each kernel coordinate. Sum elementwise products to obtain one response. Move by the stated stride and repeat. For pooling, replace the weighted product with a fixed aggregate. Two stacked stride-one 3-by-3 local operations have a 5-by-5 receptive field because the second neighborhood combines overlapping first-layer neighborhoods.',
      numeric='For patch [[1,2],[3,4]] and kernel [[1,0],[0,-1]], the response is 1-4=-3. Its mean pool is 2.5 and max pool is four. These summaries answer different questions and are not interchangeable.',
      code='''patch=[[1.,2.],[3.,4.]]; kernel=[[1.,0.],[0.,-1.]]
response=sum(patch[i][j]*kernel[i][j] for i in range(2) for j in range(2))
values=[v for row in patch for v in row]
assert response==-3. and sum(values)/len(values)==2.5 and max(values)==4.''',
      numpy='''import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
X=np.arange(1.,10.).reshape(3,3); W=np.array([[1.,0.],[0.,-1.]])
patches=sliding_window_view(X,(2,2)); Y=np.einsum('ijab,ab->ij',patches,W)
np.testing.assert_allclose(Y,np.full((2,2),-4.))
np.testing.assert_allclose(patches.mean(axis=(-1,-2)),[[3.,4.],[6.,7.]])''',
      framework='SciPy correlate2d matches the unflipped operator used here; convolve2d flips its kernel and can differ for asymmetric filters.\n\n```python\nimport numpy as np\nfrom scipy.signal import correlate2d\nX=np.arange(1.,10.).reshape(3,3); W=np.array([[1.,0.],[0.,-1.]])\nnp.testing.assert_allclose(correlate2d(X,W,mode="valid"),np.full((2,2),-4.))\n```',
      output='Every valid patch has the same diagonal difference on this synthetic ramp. The result checks kernel orientation and placement; it is not a trained edge detector evaluation.',
      visual='image grid -> overlapping patches -> shared kernel sums -> response map\n                                  -> mean / max -> pooled map',
      practical='Write border, stride and channel conventions before comparing libraries. Test an asymmetric kernel so accidental flipping is visible. Evaluate whether downsampling removes small target structures.',
      assumptions='The core operator has one channel, unit stride and valid padding. The image ramp is synthetic and chosen for exact arithmetic.',
      advantages='Local shared operations are efficient and interpretable at small scales. Pooling reduces spatial resolution and downstream compute.',
      limits='Fixed kernels express limited patterns. Pooling discards spatial detail, while padding can create artificial edge responses.',
      mistakes='Comparing flipped and unflipped operators as if identical, using inconsistent border modes and assuming all local changes survive pooling lead to incorrect conclusions.',
      compare='Learned CNN kernels adapt to labels; fixed image kernels encode chosen operations. Strided convolution learns a downsampling transform, while pooling uses a fixed aggregate.',
      exercise='Transpose the asymmetric kernel and recompute one patch. Answer: write all four products explicitly; symmetric examples cannot reveal every orientation bug, so choose a kernel whose transpose changes coefficients.',
      problem='What receptive field results from three stride-one 3-by-3 layers without dilation? Answer: seven by seven, adding two input positions per spatial dimension at each layer.',
      quiz='Does average pooling learn separate weights for each pixel in its patch? A: yes; B: no. Answer B. It applies a fixed equal-weight aggregate.',
      project='Create a local filter laboratory using synthetic ramps, impulses and checkerboards. Deliver scratch/library equality, border comparisons, pooling information-loss examples and a short report connecting receptive field to small-object visibility.',
      interview='Why test with an impulse? Answer: it reveals placement and kernel orientation. Why do shared-weight gradients sum? Answer: each placement is another path from the same parameter to the loss.',
      summary='Kernel orientation, padding and stride define the operator. Pooling trades detail for compactness; receptive fields grow through composition.',
      refs=[('SciPy correlate2d','https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate2d.html'),('Deep Learning convolutional networks','https://www.deeplearningbook.org/contents/convnets.html')])

    author('specialized','cnn-classification',
      title='CNN image classification: from tensor contract to held-out report',
      intro='Image classification predicts one or more labels for an image. A CNN pipeline combines decoding, preprocessing, learned features and a prediction head. Its evaluation must reflect subjects and acquisition conditions rather than treating every file as independent.',
      objective='build a CPU-sized classifier specification, align logits and labels and design group-safe evaluation and error analysis.',
      why='A sequence of convolutional features needs a task head and training objective before it becomes a classifier. Correctly split data and compatible preprocessing determine whether its measured accuracy describes useful generalization.',
      use='A factory may classify parts as acceptable or defective. Images of the same physical part taken seconds apart should not appear across train and test sets, or the model may recognize acquisition conditions instead of defects.',
      intuition='The convolutional trunk extracts spatial evidence; pooling summarizes it; the head compares class scores. The final label is a decision made from those scores, not proof that the relevant object was inspected.',
      theory='For exclusive classes, use a vector of logits and categorical cross entropy. For independent labels, use separate logits and a binary objective. Input scaling and channel order must match training. Augmentation belongs in the training branch and must preserve labels; validation transformations should be deterministic unless evaluating an explicit test-time augmentation protocol. Global average pooling aggregates each feature channel, reducing head parameters compared with flattening every location. Class imbalance requires per-class metrics and potentially loss/threshold policies. Inspect failures by camera, lighting, class and subject, including out-of-distribution examples.',
      math=r'For channel feature map $H_{icuv}$, global average pooling gives $g_{ic}=(UV)^{-1}\sum_{u,v}H_{icuv}$. A linear head produces $z_i=Wg_i+b$ and exclusive-class probabilities are softmax of z.',
      symbols=r'i indexes images, c channels, u,v spatial positions and U,V spatial dimensions. g is the pooled vector, W,b the classifier head and z class scores. Pooling averages spatial evidence but does not guarantee correct localization.',
      derive='Compute feature maps with shared convolutions and activations. Average every channel over its spatial positions, retaining one scalar per channel. Apply a dense head to obtain class logits. Compare the logit vector with the observed class using a stable loss, then evaluate decisions on a held-out group-separated set.',
      numeric='A 2-by-2 feature map [[1,3],[5,7]] pools to four. With two class-head weights [1,-1] and zero biases, logits are [4,-4]. The positive class score is larger, but confidence still needs calibration and shifted-data checks.',
      code='''import math
feature=[[1.,3.],[5.,7.]]; pooled=sum(map(sum,feature))/4
logits=[pooled,-pooled]; e=[math.exp(v-max(logits)) for v in logits]
p=[v/sum(e) for v in e]
assert pooled==4 and p[0]>.99 and abs(sum(p)-1)<1e-12''',
      numpy='''import numpy as np
H=np.array([[[[1.,3.],[5.,7.]],[[2.,2.],[2.,2.]]]])
G=H.mean(axis=(2,3)); np.testing.assert_allclose(G,[[4.,2.]])
train_subjects={'s1','s2'}; test_subjects={'s3'}
assert train_subjects.isdisjoint(test_subjects)''',
      framework=optional_example('This untrained PyTorch CNN tests the complete shape path without data downloads. Real performance requires training and an independent dataset.','''import torch
model=torch.nn.Sequential(torch.nn.Conv2d(3,4,3,padding=1),torch.nn.ReLU(),torch.nn.AdaptiveAvgPool2d(1),torch.nn.Flatten(),torch.nn.Linear(4,2))
model.eval()
with torch.no_grad(): logits=model(torch.zeros(2,3,16,16))
assert logits.shape==(2,2) and torch.isfinite(logits).all()'''),
      output='The arithmetic verifies pooling and score normalization. The optional model verifies two output logits per image; random weights do not constitute an image classifier with measured usefulness.',
      visual='decode + fixed preprocessing -> convolutional trunk -> spatial pooling -> class logits -> decision',
      practical='Record preprocessing and class-name order in the artifact. Track per-class precision/recall, subject-level uncertainty and acquisition shifts. Compare with a simple feature or linear baseline.',
      assumptions='Labels refer to the entire image and the task permits the chosen augmentations. Subject IDs and acquisition metadata are available for meaningful splits.',
      advantages='CNNs exploit local structure and shared filters. Global pooling keeps the head compact and supports variable spatial feature sizes within model constraints.',
      limits='Global labels do not teach precise object localization. Spurious backgrounds, near-duplicates and lighting shifts can dominate apparent performance.',
      mistakes='Randomly splitting near-duplicate images, using training augmentation during validation unintentionally, mismatching label order and presenting saliency maps as causal explanations overstate reliability.',
      compare='Object detection predicts boxes and classes for instances; segmentation predicts pixel-level labels. Image classification supplies a coarser target and cannot be evaluated as either task.',
      exercise='Change the final head from two to five classes. Answer: preserve the pooled width and change the output width to five; update class mapping and target validation together.',
      problem='A trunk has sixteen channels. How many parameters in a three-class linear head? Answer: 16*3+3=51, independent of feature-map height and width after global pooling.',
      quiz='Does high image-level classification accuracy prove correct localization? A: yes; B: no. Answer B. A model can exploit background cues without identifying the intended region.',
      project='Create synthetic stripe images with subject-like generation groups and an optional tiny CNN. Deliver deterministic generation, group-separated splits, a measured confusion matrix when trained and tests for preprocessing and class order.',
      interview='Why pool before a dense head? Answer: it reduces dimensionality and parameters. Why inspect backgrounds? Answer: they may be shortcuts correlated with labels.',
      summary='A classifier combines feature extraction, pooling, a compatible loss and an evaluation protocol. Shape correctness is necessary; representative held-out evidence establishes usefulness.',
      refs=[('PyTorch vision transfer learning','https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html'),('PyTorch adaptive pooling','https://docs.pytorch.org/docs/stable/generated/torch.nn.AdaptiveAvgPool2d.html')])

    author('specialized','object-detection',
      title='Object detection: boxes, overlap and matching rules',
      intro='Object detection predicts object instances with class scores and spatial boxes. It adds localization, duplicate handling and matching rules beyond image classification. Small box calculations make the evaluation protocol understandable before using a detector framework.',
      objective='compute intersection-over-union, apply simple nonmaximum suppression and distinguish localization from class confidence.',
      why='An image label cannot answer where multiple objects are located. Detection represents separate instances and supports tasks such as inventory counting, inspection and scene understanding.',
      use='A warehouse camera may need to locate several packages. Missing a partially occluded package and drawing duplicate boxes around one package are different errors that a single image-level accuracy score cannot capture.',
      intuition='A detector proposes rectangles and labels. Evaluation asks whether each rectangle matches an unmatched true object of the correct class closely enough. Duplicate proposals are not extra correct detections.',
      theory='State box coordinates explicitly: this lab uses continuous [x1,y1,x2,y2] with width x2-x1 and no inclusive-pixel plus one. IoU compares intersection area with union area. Nonmaximum suppression keeps a high-score box and removes sufficiently overlapping lower-score boxes, usually per class. It is a heuristic and can suppress nearby real objects. Detection evaluation matches predictions to ground truth under score order, class and overlap thresholds; AP summarizes a precision-recall curve and varies by benchmark interpolation and thresholds. One-stage and two-stage architectures differ in proposal/scoring organization, while newer set-prediction systems can use different duplicate handling.',
      math=r'$IoU(A,B)=|A\cap B|/(|A|+|B|-|A\cap B|)$. Intersection width is $\max(0,\min(x_{2A},x_{2B})-\max(x_{1A},x_{1B}))$, with the analogous height.',
      symbols=r'A,B are valid boxes, vertical bars denote geometric area and x1,x2 horizontal lower/upper coordinates. y coordinates define height similarly. IoU lies between zero and one for valid positive-area boxes; degenerate boxes require an explicit rejection or convention.',
      derive='Find the overlapping horizontal and vertical spans, clamp negative spans to zero and multiply to get intersection area. Add box areas and subtract intersection once to get union. Divide intersection by union. Then apply the chosen class-aware matching or suppression policy rather than treating overlap alone as a correct prediction.',
      numeric='Boxes [0,0,2,2] and [1,1,3,3] each have area four and intersect in area one. Union is seven and IoU=1/7. An IoU threshold of 0.5 would not match them even if their predicted classes agree.',
      code='''def iou(a,b):
    if any(box[2]<=box[0] or box[3]<=box[1] for box in (a,b)): raise ValueError('invalid box')
    w=max(0,min(a[2],b[2])-max(a[0],b[0])); h=max(0,min(a[3],b[3])-max(a[1],b[1]))
    inter=w*h; area=lambda x:(x[2]-x[0])*(x[3]-x[1])
    return inter/(area(a)+area(b)-inter)
assert abs(iou([0,0,2,2],[1,1,3,3])-1/7)<1e-12
assert iou([0,0,2,2],[0,0,2,2])==1.''',
      numpy='''import numpy as np
boxes=np.array([[0.,0.,2.,2.],[0.,0.,2.,2.],[3.,3.,4.,4.]])
scores=np.array([.9,.8,.7]); order=np.argsort(-scores,kind='stable')
# Identical first two boxes: keep the highest scored; third is disjoint.
assert order.tolist()==[0,1,2]
kept=[0,2]; assert len(kept)==2 and scores[kept[0]]==.9''',
      framework=optional_example('Torchvision implements optimized NMS. It requires compatible PyTorch/Torchvision builds; class grouping is the caller\'s responsibility for ordinary nms.','''import torch
from torchvision.ops import nms
boxes=torch.tensor([[0.,0.,2.,2.],[0.,0.,2.,2.],[3.,3.,4.,4.]])
scores=torch.tensor([.9,.8,.7])
assert nms(boxes,scores,.5).tolist()==[0,2]'''),
      output='IoU verifies coordinate arithmetic. The NMS fixture illustrates duplicate suppression only, not a trained detector or AP measurement. The selected result assumes all supplied boxes belong to one class.',
      visual='image -> instance proposals / set predictions -> box + class scores -> duplicate policy -> matched evaluation',
      practical='Keep resize and box transformations synchronized. Report benchmark definitions, per-class AP and small/occluded-object slices. Annotate difficult or ignored regions under a consistent policy.',
      assumptions='Boxes use the stated continuous coordinate convention and positive area. The duplicate fixture is one-class; actual benchmarks have additional matching rules.',
      advantages='Detection identifies and counts separate instances while providing inspectable spatial predictions.',
      limits='Annotation is expensive and ambiguous under occlusion. Box overlap does not capture precise object shape, and suppression can merge nearby instances.',
      mistakes='Mixing center-width and corner coordinates, adding an unexplained plus one, suppressing across classes and counting several predictions for one object as several true positives inflate errors or scores.',
      compare='Classification labels the image, detection labels instances with boxes and segmentation assigns finer spatial masks. Choose labels and metrics according to the application.',
      exercise='Evaluate two disjoint unit boxes. Answer: intersection is zero and IoU is zero. Add a test for identical boxes and reject a zero-area box.',
      problem='Two area-four boxes overlap by area two. What is IoU? Answer: 2/(4+4-2)=1/3, not overlap divided by one box area.',
      quiz='Can duplicate detections of the same true object all count as correct matches under ordinary one-to-one evaluation? A: yes; B: no. Answer B. After one match, extra detections are duplicates under the specified protocol.',
      project='Build a synthetic box-evaluation tool with ground-truth rectangles and scored predictions. Deliver coordinate validation, IoU, greedy one-to-one matching, duplicate tests and precision-recall points. A pretrained detector extension must label downloads and measured inference separately.',
      interview='Why class-aware NMS? Answer: overlapping boxes of different classes may represent different valid objects. Why report overlap thresholds? Answer: stricter localization changes which predictions match.',
      summary='Detection correctness depends on coordinates, overlap, class, duplicates and matching protocol. Verify small numerical cases before interpreting AP.',
      refs=[('Torchvision NMS','https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html'),('COCO detection evaluation','https://cocodataset.org/#detection-eval')])

    author('specialized','segmentation',
      title='Segmentation: pixel labels, overlap metrics and mask integrity',
      intro='Segmentation predicts spatial labels more precisely than a bounding box. Semantic segmentation assigns classes to pixels; instance segmentation also separates individual objects. Mask geometry, ignored pixels and class imbalance define both training and evaluation.',
      objective='calculate binary IoU and Dice, preserve categorical masks through resizing and distinguish semantic from instance targets.',
      why='A coarse image class or rectangle cannot measure the exact region occupied by a defect or object. Pixel-level targets support area estimation and boundary-sensitive decisions.',
      use='A road-scene system may label drivable surface at each pixel. Small foreground regions can be overwhelmed by background accuracy, so overlap and per-class evaluation are more informative than overall pixel accuracy alone.',
      intuition='Color every pixel according to its class. For instance segmentation, attach a different object identity to separate regions even when their class is the same. Evaluation compares predicted regions with reference regions under explicit rules.',
      theory='Semantic targets are categorical class IDs, not continuous intensities. Geometric augmentation must transform image and mask together; interpolating mask IDs bilinearly can create invalid labels. Per-pixel cross entropy uses logits per class, while binary masks can use logits-based BCE. Dice-style losses emphasize overlap but vary in smoothing and reduction conventions. Ignored pixels must be removed from both loss and metric denominators. Empty-ground-truth and empty-prediction cases need a stated convention. Boundary errors and minority classes may require separate metrics or slices, since one global overlap score can conceal important failures.',
      math=r'For binary foreground sets A and B, $IoU=|A\cap B|/|A\cup B|$ and $Dice=2|A\cap B|/(|A|+|B|)$. With nonempty union, $Dice=2IoU/(1+IoU)$.',
      symbols=r'A is predicted foreground, B reference foreground, intersection counts pixels in both and union counts pixels in either. Dice is also called an overlap F1 under binary set counting. Soft differentiable variants use probabilities and are not automatically identical to thresholded evaluation.',
      derive='Count foreground intersection, predicted area and reference area. Union equals both areas minus intersection. Divide to get IoU. For Dice, double intersection and divide by the sum of areas. Substitute union plus intersection for that sum to obtain the relation between the two metrics.',
      numeric='If a prediction contains three foreground pixels, the reference contains three and two overlap, union is four. IoU=2/4=0.5 and Dice=4/6, about 0.6667. A large correct background region does not enter these foreground overlap numerators.',
      code='''pred={0,1,2}; gold={1,2,3}
inter=len(pred&gold); union=len(pred|gold)
iou=inter/union; dice=2*inter/(len(pred)+len(gold))
assert iou==.5 and abs(dice-2/3)<1e-12
assert abs(dice-2*iou/(1+iou))<1e-12''',
      numpy='''import numpy as np
pred=np.array([[1,1],[1,0]],dtype=bool); gold=np.array([[0,1],[1,1]],dtype=bool)
inter=np.logical_and(pred,gold).sum(); union=np.logical_or(pred,gold).sum()
assert inter==2 and union==4
mask=np.array([[0,1],[2,255]],dtype=np.uint8); valid=mask!=255
assert set(np.unique(mask[valid]))=={0,1,2}''',
      framework=optional_example('A minimal PyTorch per-pixel head returns class logits on the same spatial grid. A real encoder-decoder or segmentation framework adds receptive field and resolution handling.','''import torch
head=torch.nn.Conv2d(4,3,kernel_size=1)
features=torch.zeros(2,4,8,8); targets=torch.zeros(2,8,8,dtype=torch.long)
logits=head(features)
loss=torch.nn.functional.cross_entropy(logits,targets)
assert logits.shape==(2,3,8,8) and torch.isfinite(loss)'''),
      output='The exact sets and array masks agree on overlap. The ignored-label fixture demonstrates denominator eligibility; it does not claim the code has trained a segmentation model.',
      visual='image + aligned categorical mask -> dense logits -> pixel decisions -> valid-region overlap / boundary checks',
      practical='Validate class IDs before and after augmentation. Record resolution, threshold and empty-mask policy. Report per-class metrics and examine boundaries and small regions visually.',
      assumptions='The example uses binary foreground and a shared pixel grid. The ignored value 255 is a dataset convention stated explicitly, not an additional semantic class.',
      advantages='Dense predictions support area and shape analysis. Overlap metrics focus on the target region instead of being dominated by correct background pixels.',
      limits='Pixel annotation is costly and boundaries can be ambiguous. Overlap metrics may underrepresent thin-structure or boundary-specific mistakes.',
      mistakes='Interpolating class IDs as intensities, misaligning image/mask crops, including ignored pixels in metrics and reporting only background-dominated accuracy lead to misleading results.',
      compare='Detection supplies boxes per object; semantic segmentation supplies classes per pixel; instance segmentation adds object identities. Panoptic evaluation combines semantic and instance requirements under its own protocol.',
      exercise='Make prediction and reference identical nonempty masks. Answer: intersection equals both areas, so IoU and Dice are one. Add a separate empty-empty test with a documented convention.',
      problem='If IoU is one third, what is Dice? Answer: 2*(1/3)/(1+1/3)=1/2. The metrics are related but not numerically interchangeable.',
      quiz='Is bilinear interpolation generally appropriate for categorical class-ID masks? A: yes; B: no. Answer B. It can create nonexistent intermediate labels; use a categorical-preserving transformation.',
      project='Create synthetic geometric masks with known areas and perturb their boundaries. Deliver metric code, ignored/empty cases, paired image-mask transformations and a report showing when global overlap misses thin-region errors.',
      interview='Why can pixel accuracy be deceptive? Answer: background may dominate. Why specify a threshold for binary masks? Answer: soft probabilities and hard evaluation regions are different outputs.',
      summary='Segmentation requires aligned categorical targets and explicit valid-pixel rules. IoU, Dice and boundary checks describe different aspects of spatial quality.',
      refs=[('PyTorch segmentation models','https://docs.pytorch.org/vision/stable/models.html#semantic-segmentation'),('U-Net paper','https://arxiv.org/abs/1505.04597')])

    author('specialized','transfer-learning',
      title='Transfer learning: frozen features, fine-tuning and domain shift',
      intro='Transfer learning reuses representations learned on a source task for a target task. A frozen feature extractor trains only a new head; fine-tuning updates selected source parameters too. The useful starting point and the amount of adaptation depend on domain similarity and target evidence.',
      objective='separate frozen and trainable state, count head parameters and design a baseline-versus-fine-tuning comparison.',
      why='Training a large image model from scratch can require substantial labeled data and compute. Reusing a learned representation can reduce those requirements, though negative transfer is possible when source and target differ.',
      use='A small collection of product photos may support training a compact head on top of an existing image encoder. Specialized imaging may differ enough that source preprocessing or features need careful reassessment.',
      intuition='Reuse a trained visual measuring instrument and learn a new decision rule on its readings. If the instrument misses the new task\'s important patterns, adjust some internal settings cautiously rather than assuming the old representation is universally suitable.',
      theory='Freezing gradients and selecting evaluation behavior are separate controls. A frozen backbone with BatchNorm left in training mode can still update running buffers; dropout can remain stochastic. Match pretrained preprocessing, input resolution and class-independent feature interface. Start with a head-only baseline, then optionally unfreeze later layers at a smaller learning rate and compare under the same target split. Rebuild optimizer parameter groups when trainability changes. Checkpoint provenance includes source model revision and license. Using pretrained weights requires an explicit external download or local cache; a random architecture with weights=None demonstrates mechanics but is not transfer learning.',
      math=r'With frozen encoder $h=f_{\theta_0}(x)$, target logits are $z=Wh+b$. Only W,b are optimized in a head-only baseline. For embedding width d and C classes, the head has $Cd+C$ parameters.',
      symbols=r'x is a target input, theta0 frozen source parameters, h the feature vector, W,b target head parameters, z class logits, d feature width and C target classes. Frozen parameters still participate in forward computation and may need stored nonparameter buffers.',
      derive='Run the fixed encoder on target data, obtain a d-coordinate representation and apply a C-output affine head. Count C*d weights and C biases. In fine-tuning, allow selected encoder derivatives and maintain separate learning-rate policies if needed. Evaluate whether those extra degrees of freedom improve held-out target performance.',
      numeric='A 512-dimensional encoder with a three-class head adds 512*3+3=1539 trainable parameters in a head-only setup. A frozen encoder can still have millions of stored weights; trainable count is not total memory.',
      code='''width=512; classes=3
head_parameters=width*classes+classes
assert head_parameters==1539
frozen=['backbone']; trainable=['head']
assert set(frozen).isdisjoint(trainable)''',
      numpy='''import numpy as np
features=np.array([[1.,0.],[0.,1.],[1.,1.]])
W=np.array([[1.,-1.],[.5,.5]]); b=np.zeros(2)
logits=features@W+b
assert logits.shape==(3,2)
np.testing.assert_allclose(logits[0],[1.,-1.])''',
      framework=optional_example('This no-download PyTorch example verifies freezing and head setup only. Replace the random backbone with a documented pretrained checkpoint for actual transfer; that external acquisition and its performance are not claimed here.','''import torch
backbone=torch.nn.Sequential(torch.nn.Linear(4,8),torch.nn.ReLU())
for p in backbone.parameters(): p.requires_grad_(False)
backbone.eval(); head=torch.nn.Linear(8,3)
opt=torch.optim.SGD(head.parameters(),lr=.01)
assert all(not p.requires_grad for p in backbone.parameters())
assert sum(p.numel() for p in head.parameters())==27'''),
      output='The counts and frozen flags verify the intended optimization boundary. Random feature logits are not evidence of transferred visual knowledge; actual transfer requires the separately specified source weights.',
      visual='target image -> source preprocessing -> frozen / partially tuned encoder -> new head -> target loss',
      practical='Record the checkpoint source, license and preprocessing. Compare head-only, partial fine-tuning and an appropriate simple baseline. Use target-domain validation and inspect source-domain shortcuts.',
      assumptions='The source representation is plausibly relevant and legally usable. Target splits reflect real deployment. The frozen feature interface has a known stable width.',
      advantages='Reusing learned features can reduce labeled-data and training requirements. Head-only training is an inexpensive baseline and makes trainable state clear.',
      limits='Domain mismatch can cause negative transfer. Frozen features cannot learn missing task distinctions, while extensive tuning can overfit small target sets.',
      mistakes='Calling random weights pretrained, ignoring BatchNorm buffers, using incompatible preprocessing and changing trainability without updating optimizer groups cause incorrect experiments.',
      compare='Training from scratch learns all features from target data. Linear probing freezes the encoder; partial and full fine-tuning progressively increase adaptation capacity and cost.',
      exercise='Change the head to five classes at the same width. Answer: 512*5+5=2565 parameters. Update target class mapping and output validation as well as the layer.',
      problem='Does requires_grad=False imply BatchNorm running means cannot change? Answer: no. They are buffers updated by training behavior, so mode and state handling must be explicit.',
      quiz='Does constructing a model with no pretrained weights demonstrate transfer learning? A: yes; B: no. Answer B. It verifies architecture mechanics but transfers no learned source representation.',
      project='Create an optional image transfer-learning experiment with licensed target images and a documented checkpoint. Deliver a head-only baseline, controlled unfreezing, group-safe splits, trainable counts and measured per-class results. Label download and hardware needs.',
      interview='Why a smaller encoder learning rate? Answer: to adapt useful source features cautiously. Why save preprocessing? Answer: feature behavior depends on the expected input transformation.',
      summary='Transfer reuses learned representations, not merely architectures. Control parameters, buffers, preprocessing and evaluation before claiming a target-domain benefit.',
      refs=[('PyTorch transfer learning tutorial','https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html'),('Torchvision pretrained models','https://docs.pytorch.org/vision/stable/models.html')])

    author('specialized','trend-seasonality-and-stationarity',
      title='Time series: trend, seasonality and stationarity',
      intro='Time-series observations arrive in order and can depend on earlier observations. Trend describes changing level, seasonality recurring calendar or periodic structure, and stationarity a stability property of the stochastic process. Visual patterns and statistical assumptions must be distinguished.',
      objective='separate trend and periodic structure in a synthetic series, explain weak stationarity and design chronological evaluation.',
      why='Randomly treating dated observations as exchangeable can leak future regimes into training and hide forecasting difficulty. Time structure needs explicit indexing, frequency and information-availability rules.',
      use='A staffing forecast may combine growing demand with weekly patterns. Holidays and product launches can break the historical pattern, so forecasting includes assumptions about what will remain stable.',
      intuition='Trend moves the baseline, seasonality repeats a rhythm and residual variation is what remains under the chosen decomposition. Stationarity asks whether the process\'s relevant statistical behavior stays stable as the clock moves.',
      theory='An additive decomposition represents a level/trend component, a seasonal component and remainder. Multiplicative structure instead models variation proportional to level and requires suitable positive values. Weak stationarity requires constant finite mean and covariance depending on lag rather than absolute time; it is not equivalent to a flat-looking chart or independent observations. Seasonal deterministic means can violate ordinary weak stationarity until adjusted. Missing timestamps, irregular intervals, timezone changes and data revisions require ingestion policies. Statistical tests have assumptions and limited power; no single test proves a forecasting process stationary.',
      math=r'$y_t=m_t+s_t+e_t$ is an additive decomposition. Weak stationarity requires $E[y_t]=\mu$ and $\operatorname{Cov}(y_t,y_{t+h})=\gamma(h)$ with finite second moments, independent of absolute t.',
      symbols=r't is time index, y observed value, m trend/level, s seasonal contribution and e remainder. Mu is constant process mean, h lag and gamma the lag covariance function. The remainder is defined by the decomposition and is not automatically independent white noise.',
      derive='Choose a frequency and inspect level over time. Identify repeating periods using domain knowledge and lag diagnostics. Subtract a proposed trend and seasonal component to obtain residuals. Check whether remaining means, variances and lag relationships are plausibly stable across windows. Forecast evaluation must use only information available at each origin.',
      numeric='Let m_t=10+t and seasonal pattern alternate +2,-2. At t=0,1,2,3 observations without noise are [12,9,14,11]. Subtracting the known trend yields [2,-2,2,-2], while subtracting both known components yields zeros. These are constructed components, not estimated evidence about a real series.',
      code='''trend=[10+t for t in range(4)]; seasonal=[2,-2,2,-2]
y=[m+s for m,s in zip(trend,seasonal)]
assert y==[12,9,14,11]
assert [v-m for v,m in zip(y,trend)]==seasonal
assert [v-m-s for v,m,s in zip(y,trend,seasonal)]==[0,0,0,0]''',
      numpy='''import numpy as np
t=np.arange(12); trend=10+t; season=np.tile([2.,-2.],6); y=trend+season
np.testing.assert_allclose(y-trend,season)
assert y[:6].mean()!=y[6:].mean()
train=np.arange(8); test=np.arange(8,12)
assert train.max()<test.min()''',
      framework='Pandas provides explicit dated indexing and regular-frequency checks. This is indexing, not a stationarity test or fitted decomposition.\n\n```python\nimport pandas as pd\ns=pd.Series([12.,9.,14.,11.],index=pd.date_range("2025-01-01",periods=4,freq="D"))\nassert s.index.is_monotonic_increasing and s.index.is_unique\nassert s.asfreq("D").isna().sum()==0\n```',
      output='The synthetic decomposition is exact by construction. Different half-series means expose the increasing level. The chronological index check establishes ordering but does not establish stationarity or forecastability.',
      visual='dated observations -> trend / seasonal hypotheses -> residual diagnostics -> chronological forecast evaluation',
      practical='Define forecast horizon, update cadence and data availability timestamps. Compare seasonal-naive baselines, investigate breaks and evaluate multiple rolling origins.',
      assumptions='The stated additive example uses known components and regular steps. Real seasonal periods and changes require domain evidence and estimation on training history.',
      advantages='Separating components improves explanation and baseline design. Stationarity language makes model assumptions explicit.',
      limits='Components may not be uniquely identifiable, patterns may change and residuals can remain dependent or heteroskedastic.',
      mistakes='Equating stationary with independent, estimating decomposition using future test values, ignoring missing dates and calling any repeating pattern proof of stable future seasonality overstate evidence.',
      compare='Trend models extrapolate changing level; seasonal baselines repeat past periods; stationary autoregressive models describe stable lag relationships after appropriate transformations.',
      exercise='Double the seasonal amplitude after the training period. Answer: the old seasonal component no longer describes later observations; evaluate the resulting forecast error rather than assuming decomposition remains correct.',
      problem='Can a zero-mean process with changing variance be weakly stationary? Answer: no. Constant finite second-order behavior is required, including constant variance at lag zero.',
      quiz='Does stationarity imply observations are independent? A: yes; B: no. Answer B. A stationary process can have persistent lag-dependent covariance.',
      project='Create a documented synthetic demand series with trend, seasonality and a known regime break. Deliver chronological splits, component plots, naive baselines and a report distinguishing constructed truth from estimated components.',
      interview='Why avoid random splits for forecasting? Answer: they mix future information and regimes into training. What is the difference between seasonality and a business event? Answer: recurring structure versus a potentially nonrepeating intervention.',
      summary='Time order and availability define forecasting. Trend, seasonality and stationarity are distinct concepts whose assumptions must be checked against deployment horizons.',
      refs=[('Forecasting: Principles and Practice','https://otexts.com/fpp3/components.html'),('Pandas time series','https://pandas.pydata.org/docs/user_guide/timeseries.html')])

if __name__=='__main__': run()
