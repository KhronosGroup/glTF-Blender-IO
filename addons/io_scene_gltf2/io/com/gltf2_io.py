# Copyright 2018-2026 The glTF-Blender-IO authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# NOTE: Generated from latest glTF 2.0 JSON Scheme specs using quicktype (https://github.com/quicktype/quicktype)
# command used:
# quicktype --src glTF.schema.json --src-lang schema -t gltf --lang python --python-version 3.10

# NOTE:
# This file contains the following modifications to the generated glTF 2.1 JSON Scheme code:

# - Fix min/max accessor check

# TODO: add __slots__ to all classes by extending the generator

from dataclasses import dataclass
from typing import Any, TypeVar, Callable, Type, cast


T = TypeVar("T")


def from_int(x: Any) -> int:
    assert isinstance(x, int) and not isinstance(x, bool)
    return x


def from_none(x: Any) -> Any:
    assert x is None
    return x


def from_union(fs, x):
    for f in fs:
        try:
            return f(x)
        except:
            pass
    assert False


def from_dict(f: Callable[[Any], T], x: Any) -> dict[str, T]:
    assert isinstance(x, dict)
    return {k: f(v) for (k, v) in x.items()}


def to_class(c: Type[T], x: Any) -> dict:
    assert isinstance(x, c)
    return cast(Any, x).to_dict()


def from_str(x: Any) -> str:
    assert isinstance(x, str)
    return x


def from_list(f: Callable[[Any], T], x: Any) -> list[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


def from_float(x: Any) -> float:
    assert isinstance(x, (float, int)) and not isinstance(x, bool)
    return float(x)


def from_bool(x: Any) -> bool:
    assert isinstance(x, bool)
    return x


def to_float(x: Any) -> float:
    assert isinstance(x, (int, float)) and not isinstance(x, bool)
    return x


@dataclass
class AccessorSparseIndices:
    """The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    buffer_view: int
    """The index of the buffer view containing the indices of the replaced elements."""

    component_type: int
    """The data type of the indices of the replaced elements."""

    byte_offset: int | None = None
    """The offset into the buffer view in bytes."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AccessorSparseIndices':
        assert isinstance(obj, dict)
        buffer_view = from_int(obj.get("bufferView"))
        component_type = from_int(obj.get("componentType"))
        byte_offset = from_union([from_int, from_none], obj.get("byteOffset"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AccessorSparseIndices(buffer_view, component_type, byte_offset, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["bufferView"] = from_int(self.buffer_view)
        result["componentType"] = from_int(self.component_type)
        if self.byte_offset is not None:
            result["byteOffset"] = from_union([from_int, from_none], self.byte_offset)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class AccessorSparseValues:
    """The descriptor of the source of replacement elements.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    buffer_view: int
    """The index of the buffer view containing replacement accessor elements."""

    byte_offset: int | None = None
    """The offset into the buffer view in bytes."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AccessorSparseValues':
        assert isinstance(obj, dict)
        buffer_view = from_int(obj.get("bufferView"))
        byte_offset = from_union([from_int, from_none], obj.get("byteOffset"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AccessorSparseValues(buffer_view, byte_offset, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["bufferView"] = from_int(self.buffer_view)
        if self.byte_offset is not None:
            result["byteOffset"] = from_union([from_int, from_none], self.byte_offset)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class AccessorSparse:
    """The descriptor of sparsely-encoded accessor elements.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    count: int
    """The number of replaced accessor elements."""

    indices: AccessorSparseIndices
    values: AccessorSparseValues
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AccessorSparse':
        assert isinstance(obj, dict)
        count = from_int(obj.get("count"))
        indices = AccessorSparseIndices.from_dict(obj.get("indices"))
        values = AccessorSparseValues.from_dict(obj.get("values"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AccessorSparse(count, indices, values, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["count"] = from_int(self.count)
        result["indices"] = to_class(AccessorSparseIndices, self.indices)
        result["values"] = to_class(AccessorSparseValues, self.values)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Accessor:
    """Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    component_type: int
    """The data type of the accessor's components."""

    count: int
    """The number of elements provided by the accessor."""

    type: str
    """The dimensionality of the accessor elements."""

    buffer_view: int | None = None
    """The index of the buffer view. When undefined, elements are sourced from an infinite
    sequence of zero bytes or provided by an extension.
    """
    byte_offset: int | None = None
    """The offset into the buffer view in bytes."""

    max: list[float] | None = None
    """Maximum value of each component as provided by the accessor. Array length corresponds to
    the accessor's type.
    """
    min: list[float] | None = None
    """Minimum value of each component as provided by the accessor. Array length corresponds to
    the accessor's type.
    """
    normalized: bool | None = None
    """Specifies whether integer values are normalized (divided by the component type's maximum
    possible value) before usage.
    """
    sparse: AccessorSparse | None = None
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Accessor':
        assert isinstance(obj, dict)
        component_type = from_int(obj.get("componentType"))
        count = from_int(obj.get("count"))
        type = from_str(obj.get("type"))
        buffer_view = from_union([from_int, from_none], obj.get("bufferView"))
        byte_offset = from_union([from_int, from_none], obj.get("byteOffset"))
        max = from_union([lambda x: from_list(from_float, x), from_none], obj.get("max"))
        min = from_union([lambda x: from_list(from_float, x), from_none], obj.get("min"))
        normalized = from_union([from_bool, from_none], obj.get("normalized"))
        sparse = from_union([AccessorSparse.from_dict, from_none], obj.get("sparse"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Accessor(
            component_type,
            count,
            type,
            buffer_view,
            byte_offset,
            max,
            min,
            normalized,
            sparse,
            name,
            extensions,
            extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["componentType"] = from_int(self.component_type)
        result["count"] = from_int(self.count)
        result["type"] = from_str(self.type)
        if self.buffer_view is not None:
            result["bufferView"] = from_union([from_int, from_none], self.buffer_view)
        if self.byte_offset is not None:
            result["byteOffset"] = from_union([from_int, from_none], self.byte_offset)
        if self.max is not None:
            result["max"] = from_union([lambda x: from_list(to_float, x), from_none], self.max)
        if self.min is not None:
            result["min"] = from_union([lambda x: from_list(to_float, x), from_none], self.min)
        if self.normalized is not None:
            result["normalized"] = from_union([from_bool, from_none], self.normalized)
        if self.sparse is not None:
            result["sparse"] = from_union([lambda x: to_class(AccessorSparse, x), from_none], self.sparse)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class AnimationChannelTarget:
    """The descriptor of the animated property.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    path: str
    """The identifier of the animated property, such as the property name."""

    node: int | None = None
    """The index of the node containing the animated property. When undefined, the target is
    defined by other means.
    """
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AnimationChannelTarget':
        assert isinstance(obj, dict)
        path = from_str(obj.get("path"))
        node = from_union([from_int, from_none], obj.get("node"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AnimationChannelTarget(path, node, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["path"] = from_str(self.path)
        if self.node is not None:
            result["node"] = from_union([from_int, from_none], self.node)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class AnimationChannel:
    """The descriptor of the animated property combined with the sampler providing its keyframe
    data.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    sampler: int
    """The index of the animation sampler."""

    target: AnimationChannelTarget
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AnimationChannel':
        assert isinstance(obj, dict)
        sampler = from_int(obj.get("sampler"))
        target = AnimationChannelTarget.from_dict(obj.get("target"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AnimationChannel(sampler, target, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["sampler"] = from_int(self.sampler)
        result["target"] = to_class(AnimationChannelTarget, self.target)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class AnimationSampler:
    """Combination of timestamps, keyframe data, and the interpolation mode.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    input: int
    """The index of the accessor providing keyframe timestamps."""

    output: int
    """The index of the accessor providing keyframe property values and additional values as
    needed by the interpolation mode.
    """
    interpolation: str | None = None
    """Interpolation mode used to compute animated property values between keyframes."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'AnimationSampler':
        assert isinstance(obj, dict)
        input = from_int(obj.get("input"))
        output = from_int(obj.get("output"))
        interpolation = from_union([from_str, from_none], obj.get("interpolation"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return AnimationSampler(input, output, interpolation, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["input"] = from_int(self.input)
        result["output"] = from_int(self.output)
        if self.interpolation is not None:
            result["interpolation"] = from_union([from_str, from_none], self.interpolation)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Animation:
    """Descriptors of the animated properties (channels) and their keyframe data (samplers).

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    channels: list[AnimationChannel]
    """An array of animation channels."""

    samplers: list[AnimationSampler]
    """An array of animation samplers."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Animation':
        assert isinstance(obj, dict)
        channels = from_list(AnimationChannel.from_dict, obj.get("channels"))
        samplers = from_list(AnimationSampler.from_dict, obj.get("samplers"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Animation(channels, samplers, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["channels"] = from_list(lambda x: to_class(AnimationChannel, x), self.channels)
        result["samplers"] = from_list(lambda x: to_class(AnimationSampler, x), self.samplers)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Asset:
    """Metadata about the glTF asset.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    version: str
    """The glTF version that the asset targets."""

    copyright: str | None = None
    """The copyright message suitable for display to credit the content creator."""

    generator: str | None = None
    """The tool used to generate the asset."""

    min_version: str | None = None
    """The minimum glTF version that the asset targets."""

    thumbnail: int | None = None
    """The index of the image in the `images` array to use as a thumbnail for this asset. The
    image **SHOULD** be a common, widely-supported format, but **MAY** have any media type.
    """
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Asset':
        assert isinstance(obj, dict)
        version = from_str(obj.get("version"))
        copyright = from_union([from_str, from_none], obj.get("copyright"))
        generator = from_union([from_str, from_none], obj.get("generator"))
        min_version = from_union([from_str, from_none], obj.get("minVersion"))
        thumbnail = from_union([from_int, from_none], obj.get("thumbnail"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Asset(version, copyright, generator, min_version, thumbnail, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["version"] = from_str(self.version)
        if self.copyright is not None:
            result["copyright"] = from_union([from_str, from_none], self.copyright)
        if self.generator is not None:
            result["generator"] = from_union([from_str, from_none], self.generator)
        if self.min_version is not None:
            result["minVersion"] = from_union([from_str, from_none], self.min_version)
        if self.thumbnail is not None:
            result["thumbnail"] = from_union([from_int, from_none], self.thumbnail)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class BufferView:
    """A span of bytes in a buffer.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    buffer: int
    """The index of the buffer."""

    byte_length: int
    """The length of the buffer view in bytes."""

    byte_offset: int | None = None
    """The offset into the buffer in bytes."""

    byte_stride: int | None = None
    """The stride, in bytes, between consecutive vertex attribute values."""

    target: int | None = None
    """The optional hint specifying buffer view usage."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'BufferView':
        assert isinstance(obj, dict)
        buffer = from_int(obj.get("buffer"))
        byte_length = from_int(obj.get("byteLength"))
        byte_offset = from_union([from_int, from_none], obj.get("byteOffset"))
        byte_stride = from_union([from_int, from_none], obj.get("byteStride"))
        target = from_union([from_int, from_none], obj.get("target"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return BufferView(buffer, byte_length, byte_offset, byte_stride, target, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["buffer"] = from_int(self.buffer)
        result["byteLength"] = from_int(self.byte_length)
        if self.byte_offset is not None:
            result["byteOffset"] = from_union([from_int, from_none], self.byte_offset)
        if self.byte_stride is not None:
            result["byteStride"] = from_union([from_int, from_none], self.byte_stride)
        if self.target is not None:
            result["target"] = from_union([from_int, from_none], self.target)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Buffer:
    """Reference to a binary buffer resource.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    byte_length: int
    """The length of the buffer in bytes."""

    chunk: int | None = None
    """The index of the chunk that contains the buffer data."""

    uri: str | None = None
    """The identifier used to retrieve the buffer data."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Buffer':
        assert isinstance(obj, dict)
        byte_length = from_int(obj.get("byteLength"))
        chunk = from_union([from_int, from_none], obj.get("chunk"))
        uri = from_union([from_str, from_none], obj.get("uri"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Buffer(byte_length, chunk, uri, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["byteLength"] = from_int(self.byte_length)
        if self.chunk is not None:
            result["chunk"] = from_union([from_int, from_none], self.chunk)
        if self.uri is not None:
            result["uri"] = from_union([from_str, from_none], self.uri)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class CameraOrthographic:
    """Orthographic projection parameters.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    xmag: float
    """Horizontal magnification of the view."""

    ymag: float
    """The vertical magnification of the view."""

    zfar: float
    """The distance to the far clipping plane."""

    znear: float
    """The distance to the near clipping plane."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'CameraOrthographic':
        assert isinstance(obj, dict)
        xmag = from_float(obj.get("xmag"))
        ymag = from_float(obj.get("ymag"))
        zfar = from_float(obj.get("zfar"))
        znear = from_float(obj.get("znear"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return CameraOrthographic(xmag, ymag, zfar, znear, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["xmag"] = to_float(self.xmag)
        result["ymag"] = to_float(self.ymag)
        result["zfar"] = to_float(self.zfar)
        result["znear"] = to_float(self.znear)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class CameraPerspective:
    """Perspective projection parameters.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    yfov: float
    """The vertical field of view in radians."""

    znear: float
    """The floating-point distance to the near clipping plane."""

    aspect_ratio: float | None = None
    """The floating-point aspect ratio of the field of view. When undefined, the camera uses the
    viewport's aspect ratio.
    """
    zfar: float | None = None
    """The distance to the far clipping plane. When undefined, the far clipping plane is at
    infinity.
    """
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'CameraPerspective':
        assert isinstance(obj, dict)
        yfov = from_float(obj.get("yfov"))
        znear = from_float(obj.get("znear"))
        aspect_ratio = from_union([from_float, from_none], obj.get("aspectRatio"))
        zfar = from_union([from_float, from_none], obj.get("zfar"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return CameraPerspective(yfov, znear, aspect_ratio, zfar, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["yfov"] = to_float(self.yfov)
        result["znear"] = to_float(self.znear)
        if self.aspect_ratio is not None:
            result["aspectRatio"] = from_union([to_float, from_none], self.aspect_ratio)
        if self.zfar is not None:
            result["zfar"] = from_union([to_float, from_none], self.zfar)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Camera:
    """Camera's parameters.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    type: str
    """The projection type."""

    orthographic: CameraOrthographic | None = None
    perspective: CameraPerspective | None = None
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Camera':
        assert isinstance(obj, dict)
        type = from_str(obj.get("type"))
        orthographic = from_union([CameraOrthographic.from_dict, from_none], obj.get("orthographic"))
        perspective = from_union([CameraPerspective.from_dict, from_none], obj.get("perspective"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Camera(type, orthographic, perspective, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["type"] = from_str(self.type)
        if self.orthographic is not None:
            result["orthographic"] = from_union(
                [lambda x: to_class(CameraOrthographic, x), from_none], self.orthographic)
        if self.perspective is not None:
            result["perspective"] = from_union([lambda x: to_class(CameraPerspective, x), from_none], self.perspective)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class ExternalAsset:
    """An external asset that references a file in the `files` array and may be instantiated by
    any node.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    file: int
    """The index of the file reference used for this external asset."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'ExternalAsset':
        assert isinstance(obj, dict)
        file = from_int(obj.get("file"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return ExternalAsset(file, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["file"] = from_int(self.file)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class FileReferenceToExternalFileRemapAlias:
    """Used to alias files referenced within an external file to other paths by the parent.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    alias: str
    """String alias matched against an inner path."""

    file: int
    """The index of the file in the files array."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'FileReferenceToExternalFileRemapAlias':
        assert isinstance(obj, dict)
        alias = from_str(obj.get("alias"))
        file = from_int(obj.get("file"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return FileReferenceToExternalFileRemapAlias(alias, file, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["alias"] = from_str(self.alias)
        result["file"] = from_int(self.file)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class FileReference:
    """A reference to an external file. Files **MAY** be referenced by a URI (or IRI) or a
    buffer view index.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    mime_type: str
    """The media type or MIME type of the external file."""

    aliases: list[FileReferenceToExternalFileRemapAlias] | None = None
    """An array of aliases used for files within this external file. Aliases allow overriding
    inner file URIs.
    """
    buffer_view: int | None = None
    """The index of the bufferView that contains the file data."""

    uri: str | None = None
    """The URI (or IRI) of the external file."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'FileReference':
        assert isinstance(obj, dict)
        mime_type = from_str(obj.get("mimeType"))
        aliases = from_union([lambda x: from_list(
            FileReferenceToExternalFileRemapAlias.from_dict, x), from_none], obj.get("aliases"))
        buffer_view = from_union([from_int, from_none], obj.get("bufferView"))
        uri = from_union([from_str, from_none], obj.get("uri"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return FileReference(mime_type, aliases, buffer_view, uri, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["mimeType"] = from_str(self.mime_type)
        if self.aliases is not None:
            result["aliases"] = from_union([lambda x: from_list(lambda x: to_class(
                FileReferenceToExternalFileRemapAlias, x), x), from_none], self.aliases)
        if self.buffer_view is not None:
            result["bufferView"] = from_union([from_int, from_none], self.buffer_view)
        if self.uri is not None:
            result["uri"] = from_union([from_str, from_none], self.uri)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Image:
    """Reference to an image resource.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    buffer_view: int | None = None
    """The index of the buffer view that contains the image data. Not applicable to images
    sourced from IRIs.
    """
    mime_type: str | None = None
    """The media type of the image. Required when the image is sourced from a buffer view."""

    uri: str | None = None
    """The identifier used to retrieve the image data. Not applicable to images sourced from
    buffer views.
    """
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Image':
        assert isinstance(obj, dict)
        buffer_view = from_union([from_int, from_none], obj.get("bufferView"))
        mime_type = from_union([from_str, from_none], obj.get("mimeType"))
        uri = from_union([from_str, from_none], obj.get("uri"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Image(buffer_view, mime_type, uri, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.buffer_view is not None:
            result["bufferView"] = from_union([from_int, from_none], self.buffer_view)
        if self.mime_type is not None:
            result["mimeType"] = from_union([from_str, from_none], self.mime_type)
        if self.uri is not None:
            result["uri"] = from_union([from_str, from_none], self.uri)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class EmissiveTexture:
    """The emissive texture binding object.

    The base color texture binding object.

    The metallic-roughness texture binding object.

    Texture index and the index of the associated texture coordinate set.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    index: int
    """The index of the texture."""

    tex_coord: int | None = None
    """The index of the texture coordinate set."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'EmissiveTexture':
        assert isinstance(obj, dict)
        index = from_int(obj.get("index"))
        tex_coord = from_union([from_int, from_none], obj.get("texCoord"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return EmissiveTexture(index, tex_coord, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["index"] = from_int(self.index)
        if self.tex_coord is not None:
            result["texCoord"] = from_union([from_int, from_none], self.tex_coord)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class NormalTexture:
    """The tangent-space normal texture binding object.

    Tangent-space normal texture index, its scale, and the index of the associated texture
    coordinate set.

    The emissive texture binding object.

    Texture index and the index of the associated texture coordinate set.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    index: int
    """The index of the texture."""

    scale: float | None = None
    """The scalar parameter applied to each normal vector of the texture. This value scales the
    normal vector in X and Y directions after it is reconstructed from the texture's RGB
    values.
    """
    tex_coord: int | None = None
    """The index of the texture coordinate set."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'NormalTexture':
        assert isinstance(obj, dict)
        index = from_int(obj.get("index"))
        scale = from_union([from_float, from_none], obj.get("scale"))
        tex_coord = from_union([from_int, from_none], obj.get("texCoord"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return NormalTexture(index, scale, tex_coord, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["index"] = from_int(self.index)
        if self.scale is not None:
            result["scale"] = from_union([to_float, from_none], self.scale)
        if self.tex_coord is not None:
            result["texCoord"] = from_union([from_int, from_none], self.tex_coord)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class OcclusionTexture:
    """The occlusion texture binding object.

    Occlusion texture index, its strength, and the index of the associated texture coordinate
    set.

    The emissive texture binding object.

    Texture index and the index of the associated texture coordinate set.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    index: int
    """The index of the texture."""

    strength: float | None = None
    """A scalar parameter controlling the amount of occlusion applied. A value of zero means no
    occlusion; a value of one means the occlusion value sampled from the occlusion texture;
    intermediate values interpolate the occlusion linearly.
    """
    tex_coord: int | None = None
    """The index of the texture coordinate set."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'OcclusionTexture':
        assert isinstance(obj, dict)
        index = from_int(obj.get("index"))
        strength = from_union([from_float, from_none], obj.get("strength"))
        tex_coord = from_union([from_int, from_none], obj.get("texCoord"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return OcclusionTexture(index, strength, tex_coord, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["index"] = from_int(self.index)
        if self.strength is not None:
            result["strength"] = from_union([to_float, from_none], self.strength)
        if self.tex_coord is not None:
            result["texCoord"] = from_union([from_int, from_none], self.tex_coord)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class PbrMetallicRoughness:
    """A set of parameter values that are used to define the metallic-roughness material model
    from Physically-Based Rendering (PBR) methodology.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    base_color_factor: list[float] | None = None
    """The linear factors for the base color of the material."""

    base_color_texture: EmissiveTexture | None = None
    """The base color texture binding object."""

    metallic_factor: float | None = None
    """The linear factor for the metalness of the material."""

    metallic_roughness_texture: EmissiveTexture | None = None
    """The metallic-roughness texture binding object."""

    roughness_factor: float | None = None
    """The linear factor for the roughness of the material."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'PbrMetallicRoughness':
        assert isinstance(obj, dict)
        base_color_factor = from_union([lambda x: from_list(from_float, x), from_none], obj.get("baseColorFactor"))
        base_color_texture = from_union([EmissiveTexture.from_dict, from_none], obj.get("baseColorTexture"))
        metallic_factor = from_union([from_float, from_none], obj.get("metallicFactor"))
        metallic_roughness_texture = from_union(
            [EmissiveTexture.from_dict, from_none], obj.get("metallicRoughnessTexture"))
        roughness_factor = from_union([from_float, from_none], obj.get("roughnessFactor"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return PbrMetallicRoughness(
            base_color_factor,
            base_color_texture,
            metallic_factor,
            metallic_roughness_texture,
            roughness_factor,
            extensions,
            extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.base_color_factor is not None:
            result["baseColorFactor"] = from_union(
                [lambda x: from_list(to_float, x), from_none], self.base_color_factor)
        if self.base_color_texture is not None:
            result["baseColorTexture"] = from_union(
                [lambda x: to_class(EmissiveTexture, x), from_none], self.base_color_texture)
        if self.metallic_factor is not None:
            result["metallicFactor"] = from_union([to_float, from_none], self.metallic_factor)
        if self.metallic_roughness_texture is not None:
            result["metallicRoughnessTexture"] = from_union(
                [lambda x: to_class(EmissiveTexture, x), from_none], self.metallic_roughness_texture)
        if self.roughness_factor is not None:
            result["roughnessFactor"] = from_union([to_float, from_none], self.roughness_factor)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Material:
    """The material parameters.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    alpha_cutoff: float | None = None
    """The alpha cutoff value. Applies only when the alpha rendering mode is Mask."""

    alpha_mode: str | None = None
    """The alpha rendering mode."""

    double_sided: bool | None = None
    """Specifies whether the material is double sided."""

    emissive_factor: list[float] | None = None
    """The linear factors for the emissive color of the material."""

    emissive_strength: float | None = None
    """The multiplier for the luminance of the emissive light source."""

    emissive_texture: EmissiveTexture | None = None
    """The emissive texture binding object."""

    normal_texture: NormalTexture | None = None
    """The tangent-space normal texture binding object."""

    occlusion_texture: OcclusionTexture | None = None
    """The occlusion texture binding object."""

    pbr_metallic_roughness: PbrMetallicRoughness | None = None
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Material':
        assert isinstance(obj, dict)
        alpha_cutoff = from_union([from_float, from_none], obj.get("alphaCutoff"))
        alpha_mode = from_union([from_str, from_none], obj.get("alphaMode"))
        double_sided = from_union([from_bool, from_none], obj.get("doubleSided"))
        emissive_factor = from_union([lambda x: from_list(from_float, x), from_none], obj.get("emissiveFactor"))
        emissive_strength = from_union([from_float, from_none], obj.get("emissiveStrength"))
        emissive_texture = from_union([EmissiveTexture.from_dict, from_none], obj.get("emissiveTexture"))
        normal_texture = from_union([NormalTexture.from_dict, from_none], obj.get("normalTexture"))
        occlusion_texture = from_union([OcclusionTexture.from_dict, from_none], obj.get("occlusionTexture"))
        pbr_metallic_roughness = from_union(
            [PbrMetallicRoughness.from_dict, from_none], obj.get("pbrMetallicRoughness"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Material(
            alpha_cutoff,
            alpha_mode,
            double_sided,
            emissive_factor,
            emissive_strength,
            emissive_texture,
            normal_texture,
            occlusion_texture,
            pbr_metallic_roughness,
            name,
            extensions,
            extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.alpha_cutoff is not None:
            result["alphaCutoff"] = from_union([to_float, from_none], self.alpha_cutoff)
        if self.alpha_mode is not None:
            result["alphaMode"] = from_union([from_str, from_none], self.alpha_mode)
        if self.double_sided is not None:
            result["doubleSided"] = from_union([from_bool, from_none], self.double_sided)
        if self.emissive_factor is not None:
            result["emissiveFactor"] = from_union([lambda x: from_list(to_float, x), from_none], self.emissive_factor)
        if self.emissive_strength is not None:
            result["emissiveStrength"] = from_union([to_float, from_none], self.emissive_strength)
        if self.emissive_texture is not None:
            result["emissiveTexture"] = from_union(
                [lambda x: to_class(EmissiveTexture, x), from_none], self.emissive_texture)
        if self.normal_texture is not None:
            result["normalTexture"] = from_union([lambda x: to_class(NormalTexture, x), from_none], self.normal_texture)
        if self.occlusion_texture is not None:
            result["occlusionTexture"] = from_union(
                [lambda x: to_class(OcclusionTexture, x), from_none], self.occlusion_texture)
        if self.pbr_metallic_roughness is not None:
            result["pbrMetallicRoughness"] = from_union(
                [lambda x: to_class(PbrMetallicRoughness, x), from_none], self.pbr_metallic_roughness)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class MeshPrimitive:
    """Geometry to be rendered with the given material.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    attributes: dict[str, int]
    """A JSON object that maps attribute semantic names to the indices of accessors providing
    the corresponding data.
    """
    indices: int | None = None
    """The index of the accessor that provides the vertex indices. When undefined, the mesh
    primitive uses non-indexed geometry.
    """
    material: int | None = None
    """The index of the material to apply to the mesh primitive."""

    mode: int | None = None
    """The topology type of the mesh primitive."""

    targets: list[dict[str, int]] | None = None
    """An array of morph targets."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'MeshPrimitive':
        assert isinstance(obj, dict)
        attributes = from_dict(from_int, obj.get("attributes"))
        indices = from_union([from_int, from_none], obj.get("indices"))
        material = from_union([from_int, from_none], obj.get("material"))
        mode = from_union([from_int, from_none], obj.get("mode"))
        targets = from_union([lambda x: from_list(lambda x: from_dict(from_int, x), x), from_none], obj.get("targets"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return MeshPrimitive(attributes, indices, material, mode, targets, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["attributes"] = from_dict(from_int, self.attributes)
        if self.indices is not None:
            result["indices"] = from_union([from_int, from_none], self.indices)
        if self.material is not None:
            result["material"] = from_union([from_int, from_none], self.material)
        if self.mode is not None:
            result["mode"] = from_union([from_int, from_none], self.mode)
        if self.targets is not None:
            result["targets"] = from_union([lambda x: from_list(
                lambda x: from_dict(from_int, x), x), from_none], self.targets)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Mesh:
    """Mesh primitives to instantiate.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    primitives: list[MeshPrimitive]
    """An array of mesh primitives."""

    weights: list[float] | None = None
    """Default morph target weights. The number of array elements matches the number of morph
    targets of the mesh.
    """
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Mesh':
        assert isinstance(obj, dict)
        primitives = from_list(MeshPrimitive.from_dict, obj.get("primitives"))
        weights = from_union([lambda x: from_list(from_float, x), from_none], obj.get("weights"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Mesh(primitives, weights, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["primitives"] = from_list(lambda x: to_class(MeshPrimitive, x), self.primitives)
        if self.weights is not None:
            result["weights"] = from_union([lambda x: from_list(to_float, x), from_none], self.weights)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class BoundingVolume:
    """The bounding volume of the node.

    A bounding volume.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    shape: int
    """The index of the shape in the top-level `shapes` array used for this bounding volume.
    Required.
    """
    rotation: list[float] | None = None
    """The bounding volume's unit quaternion rotation relative to the node's local coordinate
    system.
    """
    scale: list[float] | None = None
    """The bounding volume's scale along the rotated local X, Y, and Z axes."""

    translation: list[float] | None = None
    """The bounding volume's translation along the node's local X, Y, and Z axes."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'BoundingVolume':
        assert isinstance(obj, dict)
        shape = from_int(obj.get("shape"))
        rotation = from_union([lambda x: from_list(from_float, x), from_none], obj.get("rotation"))
        scale = from_union([lambda x: from_list(from_float, x), from_none], obj.get("scale"))
        translation = from_union([lambda x: from_list(from_float, x), from_none], obj.get("translation"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return BoundingVolume(shape, rotation, scale, translation, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["shape"] = from_int(self.shape)
        if self.rotation is not None:
            result["rotation"] = from_union([lambda x: from_list(to_float, x), from_none], self.rotation)
        if self.scale is not None:
            result["scale"] = from_union([lambda x: from_list(to_float, x), from_none], self.scale)
        if self.translation is not None:
            result["translation"] = from_union([lambda x: from_list(to_float, x), from_none], self.translation)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Node:
    """A node in the node hierarchy.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    bounding_volume: BoundingVolume | None = None
    """The bounding volume of the node."""

    camera: int | None = None
    """The index of the camera."""

    children: list[int] | None = None
    """The indices of the node's children."""

    external_asset: int | None = None
    """The index of the external asset in this node. Cannot be used together with `mesh`."""

    matrix: list[float] | None = None
    """A 4x4 transformation matrix stored in column-major order."""

    mesh: int | None = None
    """The index of the mesh."""

    rotation: list[float] | None = None
    """The node's unit quaternion rotation in the order (x, y, z, w), where w is the scalar."""

    scale: list[float] | None = None
    """The node's non-uniform scale, given as the scaling factors along the x, y, and z axes."""

    skin: int | None = None
    """The index of the skin to use for instantiating a mesh."""

    translation: list[float] | None = None
    """The node's translation along the x, y, and z axes."""

    visible: bool | None = None
    """The node's visibility."""

    weights: list[float] | None = None
    """The weights to use for instantiating mesh primitives with morph targets. The number of
    array elements matches the number of morph targets of the mesh.
    """
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Node':
        assert isinstance(obj, dict)
        bounding_volume = from_union([BoundingVolume.from_dict, from_none], obj.get("boundingVolume"))
        camera = from_union([from_int, from_none], obj.get("camera"))
        children = from_union([lambda x: from_list(from_int, x), from_none], obj.get("children"))
        external_asset = from_union([from_int, from_none], obj.get("externalAsset"))
        matrix = from_union([lambda x: from_list(from_float, x), from_none], obj.get("matrix"))
        mesh = from_union([from_int, from_none], obj.get("mesh"))
        rotation = from_union([lambda x: from_list(from_float, x), from_none], obj.get("rotation"))
        scale = from_union([lambda x: from_list(from_float, x), from_none], obj.get("scale"))
        skin = from_union([from_int, from_none], obj.get("skin"))
        translation = from_union([lambda x: from_list(from_float, x), from_none], obj.get("translation"))
        visible = from_union([from_bool, from_none], obj.get("visible"))
        weights = from_union([lambda x: from_list(from_float, x), from_none], obj.get("weights"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Node(
            bounding_volume,
            camera,
            children,
            external_asset,
            matrix,
            mesh,
            rotation,
            scale,
            skin,
            translation,
            visible,
            weights,
            name,
            extensions,
            extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.bounding_volume is not None:
            result["boundingVolume"] = from_union(
                [lambda x: to_class(BoundingVolume, x), from_none], self.bounding_volume)
        if self.camera is not None:
            result["camera"] = from_union([from_int, from_none], self.camera)
        if self.children is not None:
            result["children"] = from_union([lambda x: from_list(from_int, x), from_none], self.children)
        if self.external_asset is not None:
            result["externalAsset"] = from_union([from_int, from_none], self.external_asset)
        if self.matrix is not None:
            result["matrix"] = from_union([lambda x: from_list(to_float, x), from_none], self.matrix)
        if self.mesh is not None:
            result["mesh"] = from_union([from_int, from_none], self.mesh)
        if self.rotation is not None:
            result["rotation"] = from_union([lambda x: from_list(to_float, x), from_none], self.rotation)
        if self.scale is not None:
            result["scale"] = from_union([lambda x: from_list(to_float, x), from_none], self.scale)
        if self.skin is not None:
            result["skin"] = from_union([from_int, from_none], self.skin)
        if self.translation is not None:
            result["translation"] = from_union([lambda x: from_list(to_float, x), from_none], self.translation)
        if self.visible is not None:
            result["visible"] = from_union([from_bool, from_none], self.visible)
        if self.weights is not None:
            result["weights"] = from_union([lambda x: from_list(to_float, x), from_none], self.weights)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Sampler:
    """Texture sampler properties for filtering and wrapping modes.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    mag_filter: int | None = None
    """Filter used when the texture's rendered dimensions are greater than its original
    dimensions.
    """
    min_filter: int | None = None
    """Filter used when the texture's rendered dimensions are less than its original dimensions."""

    wrap_s: int | None = None
    """Wrapping mode for horizontal texture coordinates less than zero or greater than or equal
    to one.
    """
    wrap_t: int | None = None
    """Wrapping mode for vertical texture coordinates less than zero or greater than or equal to
    one.
    """
    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Sampler':
        assert isinstance(obj, dict)
        mag_filter = from_union([from_int, from_none], obj.get("magFilter"))
        min_filter = from_union([from_int, from_none], obj.get("minFilter"))
        wrap_s = from_union([from_int, from_none], obj.get("wrapS"))
        wrap_t = from_union([from_int, from_none], obj.get("wrapT"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Sampler(mag_filter, min_filter, wrap_s, wrap_t, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.mag_filter is not None:
            result["magFilter"] = from_union([from_int, from_none], self.mag_filter)
        if self.min_filter is not None:
            result["minFilter"] = from_union([from_int, from_none], self.min_filter)
        if self.wrap_s is not None:
            result["wrapS"] = from_union([from_int, from_none], self.wrap_s)
        if self.wrap_t is not None:
            result["wrapT"] = from_union([from_int, from_none], self.wrap_t)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Scene:
    """Visual objects, such as nodes, to render.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    nodes: list[int] | None = None
    """The root node indices."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Scene':
        assert isinstance(obj, dict)
        nodes = from_union([lambda x: from_list(from_int, x), from_none], obj.get("nodes"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Scene(nodes, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.nodes is not None:
            result["nodes"] = from_union([lambda x: from_list(from_int, x), from_none], self.nodes)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class BoxShape:
    """Parameter values defining a box shape.

    An axis-aligned box with a size per-axis, centered at the origin in local space, with
    normals facing outwards along each axis.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    size: list[float] | None = None
    """The size of the box in each axis in local space."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'BoxShape':
        assert isinstance(obj, dict)
        size = from_union([lambda x: from_list(from_float, x), from_none], obj.get("size"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return BoxShape(size, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.size is not None:
            result["size"] = from_union([lambda x: from_list(to_float, x), from_none], self.size)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class CapsuleShape:
    """Parameter values defining a capsule shape.

    A capsule, centered at the origin in local space with potentially different radii at each
    end, equivalent to the convex hull of two spheres located along the Y axis (in local
    space) at a specified distance, with normals facing outwards.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    height: float | None = None
    """The distance between the centers of the two capping spheres of capsule, also known as the
    mid-height.
    """
    radius_bottom: float | None = None
    """The radius of the sphere located at the bottom of the capsule (i.e. the sphere at the
    half-height along -Y)
    """
    radius_top: float | None = None
    """The radius of the sphere located at the top of the capsule (i.e. the sphere at the
    half-height along +Y)
    """
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'CapsuleShape':
        assert isinstance(obj, dict)
        height = from_union([from_float, from_none], obj.get("height"))
        radius_bottom = from_union([from_float, from_none], obj.get("radiusBottom"))
        radius_top = from_union([from_float, from_none], obj.get("radiusTop"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return CapsuleShape(height, radius_bottom, radius_top, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.height is not None:
            result["height"] = from_union([to_float, from_none], self.height)
        if self.radius_bottom is not None:
            result["radiusBottom"] = from_union([to_float, from_none], self.radius_bottom)
        if self.radius_top is not None:
            result["radiusTop"] = from_union([to_float, from_none], self.radius_top)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class ConvexMeshShape:
    """Parameter values defining a convex mesh shape.

    A convex triangular mesh shape.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    mesh: int
    """The index of the mesh defining the geometry for this shape."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'ConvexMeshShape':
        assert isinstance(obj, dict)
        mesh = from_int(obj.get("mesh"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return ConvexMeshShape(mesh, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["mesh"] = from_int(self.mesh)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class CylinderShape:
    """Parameter values defining a cylinder shape.

    A cylinder, centered at the origin in local space with potentially different radii at
    each end, equivalent to the convex hull of two circles in the X/Z plane positioned along
    the Y axis at a specified distance, with the top cap normal facing along the +Y axis, the
    bottom cap normal facing along the -Y axis, and the side normals facing outwards along
    the X/Z plane.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    height: float | None = None
    """The height of the cylinder, centered along the Y axis."""

    radius_bottom: float | None = None
    """The radius of the bottom of the cylinder (the disc located along -Y.)"""

    radius_top: float | None = None
    """The radius of the top of the cylinder (the disc located along +Y.)"""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'CylinderShape':
        assert isinstance(obj, dict)
        height = from_union([from_float, from_none], obj.get("height"))
        radius_bottom = from_union([from_float, from_none], obj.get("radiusBottom"))
        radius_top = from_union([from_float, from_none], obj.get("radiusTop"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return CylinderShape(height, radius_bottom, radius_top, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.height is not None:
            result["height"] = from_union([to_float, from_none], self.height)
        if self.radius_bottom is not None:
            result["radiusBottom"] = from_union([to_float, from_none], self.radius_bottom)
        if self.radius_top is not None:
            result["radiusTop"] = from_union([to_float, from_none], self.radius_top)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class GenericMeshShape:
    """Parameter values defining a generic mesh shape.

    A generic triangular mesh shape, which may be either concave or convex.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    mesh: int
    """The index of the mesh defining the geometry for this shape."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'GenericMeshShape':
        assert isinstance(obj, dict)
        mesh = from_int(obj.get("mesh"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return GenericMeshShape(mesh, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["mesh"] = from_int(self.mesh)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class PlaneShape:
    """Parameter values defining a plane shape.

    A plane centered at the origin in local space, optionally with finite extents, with
    normal along the +Y axis in local space. The plane is one-sided.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    size_x: float | None = None
    """The extents along the X axis in local space. If not provided, this dimension should be
    considered infinite.
    """
    size_z: float | None = None
    """The extents along the Z axis in local space. If not provided, this dimension should be
    considered infinite.
    """
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'PlaneShape':
        assert isinstance(obj, dict)
        size_x = from_union([from_float, from_none], obj.get("sizeX"))
        size_z = from_union([from_float, from_none], obj.get("sizeZ"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return PlaneShape(size_x, size_z, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.size_x is not None:
            result["sizeX"] = from_union([to_float, from_none], self.size_x)
        if self.size_z is not None:
            result["sizeZ"] = from_union([to_float, from_none], self.size_z)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class SphereShape:
    """Parameter values defining a sphere shape.

    A sphere, centered at the origin in local space with a radius equal in all directions,
    with normals facing outwards.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    radius: float | None = None
    """The radius of the sphere."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'SphereShape':
        assert isinstance(obj, dict)
        radius = from_union([from_float, from_none], obj.get("radius"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return SphereShape(radius, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.radius is not None:
            result["radius"] = from_union([to_float, from_none], self.radius)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class ShapeResource:
    """A generic, re-usable shape definition with no inherent meaning attached to it.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    type: str
    """The type of shape this shape object represents. If any properties are explicitly
    specified for the shape, the shape properties object MUST match the shape type.
    """
    box: BoxShape | None = None
    """Parameter values defining a box shape."""

    capsule: CapsuleShape | None = None
    """Parameter values defining a capsule shape."""

    convex_mesh: ConvexMeshShape | None = None
    """Parameter values defining a convex mesh shape."""

    cylinder: CylinderShape | None = None
    """Parameter values defining a cylinder shape."""

    mesh: GenericMeshShape | None = None
    """Parameter values defining a generic mesh shape."""

    plane: PlaneShape | None = None
    """Parameter values defining a plane shape."""

    sphere: SphereShape | None = None
    """Parameter values defining a sphere shape."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'ShapeResource':
        assert isinstance(obj, dict)
        type = from_str(obj.get("type"))
        box = from_union([BoxShape.from_dict, from_none], obj.get("box"))
        capsule = from_union([CapsuleShape.from_dict, from_none], obj.get("capsule"))
        convex_mesh = from_union([ConvexMeshShape.from_dict, from_none], obj.get("convexMesh"))
        cylinder = from_union([CylinderShape.from_dict, from_none], obj.get("cylinder"))
        mesh = from_union([GenericMeshShape.from_dict, from_none], obj.get("mesh"))
        plane = from_union([PlaneShape.from_dict, from_none], obj.get("plane"))
        sphere = from_union([SphereShape.from_dict, from_none], obj.get("sphere"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return ShapeResource(type, box, capsule, convex_mesh, cylinder, mesh, plane, sphere, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["type"] = from_str(self.type)
        if self.box is not None:
            result["box"] = from_union([lambda x: to_class(BoxShape, x), from_none], self.box)
        if self.capsule is not None:
            result["capsule"] = from_union([lambda x: to_class(CapsuleShape, x), from_none], self.capsule)
        if self.convex_mesh is not None:
            result["convexMesh"] = from_union([lambda x: to_class(ConvexMeshShape, x), from_none], self.convex_mesh)
        if self.cylinder is not None:
            result["cylinder"] = from_union([lambda x: to_class(CylinderShape, x), from_none], self.cylinder)
        if self.mesh is not None:
            result["mesh"] = from_union([lambda x: to_class(GenericMeshShape, x), from_none], self.mesh)
        if self.plane is not None:
            result["plane"] = from_union([lambda x: to_class(PlaneShape, x), from_none], self.plane)
        if self.sphere is not None:
            result["sphere"] = from_union([lambda x: to_class(SphereShape, x), from_none], self.sphere)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Skin:
    """Joints and matrices defining a skin.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    joints: list[int]
    """Indices of the joint nodes."""

    inverse_bind_matrices: int | None = None
    """The index of the accessor providing the inverse bind matrices. When undefined, all
    inverse bind matrices are identity.
    """
    skeleton: int | None = None
    """The index of the node to use as the skeleton root."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Skin':
        assert isinstance(obj, dict)
        joints = from_list(from_int, obj.get("joints"))
        inverse_bind_matrices = from_union([from_int, from_none], obj.get("inverseBindMatrices"))
        skeleton = from_union([from_int, from_none], obj.get("skeleton"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Skin(joints, inverse_bind_matrices, skeleton, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["joints"] = from_list(from_int, self.joints)
        if self.inverse_bind_matrices is not None:
            result["inverseBindMatrices"] = from_union([from_int, from_none], self.inverse_bind_matrices)
        if self.skeleton is not None:
            result["skeleton"] = from_union([from_int, from_none], self.skeleton)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Texture:
    """Combination of the texture's source and sampler.

    Descriptor of a finite non-empty sequence of typed values usually sourced from a buffer
    view.

    Common type for all glTF JSON objects that are elements of top-level arrays.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    sampler: int | None = None
    """The index of the sampler."""

    source: int | None = None
    """The index of the image."""

    name: str | None = None
    """The user-defined object name."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Texture':
        assert isinstance(obj, dict)
        sampler = from_union([from_int, from_none], obj.get("sampler"))
        source = from_union([from_int, from_none], obj.get("source"))
        name = from_union([from_str, from_none], obj.get("name"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Texture(sampler, source, name, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        if self.sampler is not None:
            result["sampler"] = from_union([from_int, from_none], self.sampler)
        if self.source is not None:
            result["source"] = from_union([from_int, from_none], self.source)
        if self.name is not None:
            result["name"] = from_union([from_str, from_none], self.name)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class GlTFProperty:
    """The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    pointer: str
    """JSON pointer to an existing element within the same glTF asset."""

    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'GlTFProperty':
        assert isinstance(obj, dict)
        pointer = from_str(obj.get("pointer"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return GlTFProperty(pointer, extensions, extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["pointer"] = from_str(self.pointer)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


@dataclass
class Gltf:
    """The root object for a glTF asset.

    The descriptor of the indices of replaced accessor elements.

    Common type for all glTF JSON objects that are not used as plain JSON objects.
    """
    asset: Asset
    accessors: list[Accessor] | None = None
    """An array of accessors."""

    animations: list[Animation] | None = None
    """An array of animations."""

    buffers: list[Buffer] | None = None
    """An array of buffers."""

    buffer_views: list[BufferView] | None = None
    """An array of buffer views."""

    cameras: list[Camera] | None = None
    """An array of cameras."""

    extensions_required: list[str] | None = None
    """Names of glTF extensions required to properly load the asset."""

    extensions_used: list[str] | None = None
    """Names of glTF extensions used in the asset."""

    external_assets: list[ExternalAsset] | None = None
    """An array of external assets."""

    files: list[FileReference] | None = None
    """An array of file references."""

    images: list[Image] | None = None
    """An array of images."""

    materials: list[Material] | None = None
    """An array of materials."""

    meshes: list[Mesh] | None = None
    """An array of meshes."""

    nodes: list[Node] | None = None
    """An array of nodes."""

    samplers: list[Sampler] | None = None
    """An array of samplers."""

    scene: int | None = None
    """The index of the default scene."""

    scenes: list[Scene] | None = None
    """An array of scenes."""

    shapes: list[ShapeResource] | None = None
    """An array of shapes."""

    skins: list[Skin] | None = None
    """An array of skins."""

    textures: list[Texture] | None = None
    """An array of textures."""

    unique_ids: dict[str, GlTFProperty] | None = None
    extensions: dict[str, dict[str, Any]] | None = None
    extras: Any = None

    @staticmethod
    def from_dict(obj: Any) -> 'Gltf':
        assert isinstance(obj, dict)
        asset = Asset.from_dict(obj.get("asset"))
        accessors = from_union([lambda x: from_list(Accessor.from_dict, x), from_none], obj.get("accessors"))
        animations = from_union([lambda x: from_list(Animation.from_dict, x), from_none], obj.get("animations"))
        buffers = from_union([lambda x: from_list(Buffer.from_dict, x), from_none], obj.get("buffers"))
        buffer_views = from_union([lambda x: from_list(BufferView.from_dict, x), from_none], obj.get("bufferViews"))
        cameras = from_union([lambda x: from_list(Camera.from_dict, x), from_none], obj.get("cameras"))
        extensions_required = from_union([lambda x: from_list(from_str, x), from_none], obj.get("extensionsRequired"))
        extensions_used = from_union([lambda x: from_list(from_str, x), from_none], obj.get("extensionsUsed"))
        external_assets = from_union([lambda x: from_list(ExternalAsset.from_dict, x),
                                     from_none], obj.get("externalAssets"))
        files = from_union([lambda x: from_list(FileReference.from_dict, x), from_none], obj.get("files"))
        images = from_union([lambda x: from_list(Image.from_dict, x), from_none], obj.get("images"))
        materials = from_union([lambda x: from_list(Material.from_dict, x), from_none], obj.get("materials"))
        meshes = from_union([lambda x: from_list(Mesh.from_dict, x), from_none], obj.get("meshes"))
        nodes = from_union([lambda x: from_list(Node.from_dict, x), from_none], obj.get("nodes"))
        samplers = from_union([lambda x: from_list(Sampler.from_dict, x), from_none], obj.get("samplers"))
        scene = from_union([from_int, from_none], obj.get("scene"))
        scenes = from_union([lambda x: from_list(Scene.from_dict, x), from_none], obj.get("scenes"))
        shapes = from_union([lambda x: from_list(ShapeResource.from_dict, x), from_none], obj.get("shapes"))
        skins = from_union([lambda x: from_list(Skin.from_dict, x), from_none], obj.get("skins"))
        textures = from_union([lambda x: from_list(Texture.from_dict, x), from_none], obj.get("textures"))
        unique_ids = from_union([lambda x: from_dict(GlTFProperty.from_dict, x), from_none], obj.get("uniqueIds"))
        extensions = from_union([lambda x: from_dict(lambda x: from_dict(
            lambda x: x, x), x), from_none], obj.get("extensions"))
        extras = obj.get("extras")
        return Gltf(
            asset,
            accessors,
            animations,
            buffers,
            buffer_views,
            cameras,
            extensions_required,
            extensions_used,
            external_assets,
            files,
            images,
            materials,
            meshes,
            nodes,
            samplers,
            scene,
            scenes,
            shapes,
            skins,
            textures,
            unique_ids,
            extensions,
            extras)

    def to_dict(self) -> dict:
        result: dict = {}
        result["asset"] = to_class(Asset, self.asset)
        if self.accessors is not None:
            result["accessors"] = from_union([lambda x: from_list(
                lambda x: to_class(Accessor, x), x), from_none], self.accessors)
        if self.animations is not None:
            result["animations"] = from_union([lambda x: from_list(
                lambda x: to_class(Animation, x), x), from_none], self.animations)
        if self.buffers is not None:
            result["buffers"] = from_union([lambda x: from_list(
                lambda x: to_class(Buffer, x), x), from_none], self.buffers)
        if self.buffer_views is not None:
            result["bufferViews"] = from_union([lambda x: from_list(
                lambda x: to_class(BufferView, x), x), from_none], self.buffer_views)
        if self.cameras is not None:
            result["cameras"] = from_union([lambda x: from_list(
                lambda x: to_class(Camera, x), x), from_none], self.cameras)
        if self.extensions_required is not None:
            result["extensionsRequired"] = from_union(
                [lambda x: from_list(from_str, x), from_none], self.extensions_required)
        if self.extensions_used is not None:
            result["extensionsUsed"] = from_union([lambda x: from_list(from_str, x), from_none], self.extensions_used)
        if self.external_assets is not None:
            result["externalAssets"] = from_union([lambda x: from_list(
                lambda x: to_class(ExternalAsset, x), x), from_none], self.external_assets)
        if self.files is not None:
            result["files"] = from_union([lambda x: from_list(
                lambda x: to_class(FileReference, x), x), from_none], self.files)
        if self.images is not None:
            result["images"] = from_union([lambda x: from_list(
                lambda x: to_class(Image, x), x), from_none], self.images)
        if self.materials is not None:
            result["materials"] = from_union([lambda x: from_list(
                lambda x: to_class(Material, x), x), from_none], self.materials)
        if self.meshes is not None:
            result["meshes"] = from_union([lambda x: from_list(lambda x: to_class(Mesh, x), x), from_none], self.meshes)
        if self.nodes is not None:
            result["nodes"] = from_union([lambda x: from_list(lambda x: to_class(Node, x), x), from_none], self.nodes)
        if self.samplers is not None:
            result["samplers"] = from_union([lambda x: from_list(
                lambda x: to_class(Sampler, x), x), from_none], self.samplers)
        if self.scene is not None:
            result["scene"] = from_union([from_int, from_none], self.scene)
        if self.scenes is not None:
            result["scenes"] = from_union([lambda x: from_list(
                lambda x: to_class(Scene, x), x), from_none], self.scenes)
        if self.shapes is not None:
            result["shapes"] = from_union([lambda x: from_list(
                lambda x: to_class(ShapeResource, x), x), from_none], self.shapes)
        if self.skins is not None:
            result["skins"] = from_union([lambda x: from_list(lambda x: to_class(Skin, x), x), from_none], self.skins)
        if self.textures is not None:
            result["textures"] = from_union([lambda x: from_list(
                lambda x: to_class(Texture, x), x), from_none], self.textures)
        if self.unique_ids is not None:
            result["uniqueIds"] = from_union([lambda x: from_dict(
                lambda x: to_class(GlTFProperty, x), x), from_none], self.unique_ids)
        if self.extensions is not None:
            result["extensions"] = from_union([lambda x: from_dict(
                lambda x: from_dict(lambda x: x, x), x), from_none], self.extensions)
        if self.extras is not None:
            result["extras"] = self.extras
        return result


def gltf_from_dict(s: Any) -> Gltf:
    return Gltf.from_dict(s)


def gltf_to_dict(x: Gltf) -> Any:
    return to_class(Gltf, x)
